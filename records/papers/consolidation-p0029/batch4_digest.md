# Batch 4 Digest — Ω42 papers (20 files)

Digest prepared read-only from `/home/claude/omega42`. Register status taken from `records/papers/register.json`. Files with no register entry are marked "no register entry." Named external scholars (Metzinger, Faggin, D'Ariano, Hoffman, Pribram, Douady–Couder, and others) appear only as bibliographic subjects of comparative papers. The project founder is referred to as the Originator (ESC).

Spot checks: the digester independently recomputed a number of arithmetic claims by hand or with its own code (no repository code was run). These are marked **[checked]**. Claims not marked were not re-verified.

---

## PART A — Per-file entries

### A1. `records/papers/drafts/OMEGA42-METZINGER-SELF-KNOWLEDGE.md`
- **Title:** "The Mathematical Architecture of Self-Knowledge — Ω42 and Thomas Metzinger: reflexive observation, adaptive intelligence and the limits of self-reference." v0.1, 18 Dec 2026.
- **Register:** no register entry. The header says DRAFT, author-tested and not ratified. Claude's independent review CB-705 replayed all numerical claims of §§2–9 with independent code and requested corrections. The paper's own §12 says "No Claude review receipt for this series was present in the handover when drafted."
- **Domain:** finite observability and identifiability (dynamics, information theory), presented as an analogy for philosophy of mind (self-model theory).
- **Core objects:** X=(Z/9)², T(a,b)=(b,a+b mod 9), A=[[0,1],[1,1]], with A^12=−I and A^24=I mod 9 **[checked]**. Binary sensor O_s(a,b)=1 iff (a+s) mod 9 ∈ {0,2,3,4}. History R_n(x)=(O_0(T^t x))_{t<n}. Hypothesis space H=X×Z/9 (state × sensor offset). Queries Q(t,d)=O_{s+d}(T^t x). Actuator bias r. Effective offset u=s+r.
- **Main statements:**
  - COMPUTED: known-rule class counts for n=1..9 are 2,4,8,16,31,54,70,79,81, with singletons 0,0,0,0,5,31,59,77,81. Nine readings are necessary and sufficient.
  - COMPUTED: unknown offset, passive n=24: 674 classes, 648 singletons. Two-setting singleton counts for d=1..8 are 720,672,673,697,697,673,672,720.
  - PROVED-IN-PAPER + COMPUTED: "four fixed complete-cycle settings are necessary and sufficient." At x=0 each setting gives 1 bit, and 3 bits cannot separate 9 calibrations. There are 24 optimal four-setting sets, including {0,1,2,3}.
  - PROVED-IN-PAPER: the adaptive tree has 295 leaves at depth 9 and 434 at depth 10. Its worst case of 10 is optimal since 2^9<729. Mean depth 6995/729 = 9.5953 is optimal via the Kraft inequality bound Σl ≥ 11·729−1024 **[checked: 295·9+434·10=6995; Kraft sum =1]**.
  - PROVED-IN-PAPER: the gauge symmetry (s,r)→(s+c,r−c) is unobservable, so each class has 9 triples (9^(m−1) for m offsets). An exact anchor r resolves all 6561 triples.
  - PROVED-IN-PAPER: finite belief-set intersection closes. No infinite meta-observer is needed.
  - COMPUTED: orbit counts of T9×id9 (9,9,27 at lengths 1,8,24) differ from those of T27 (1,1,3,9 at lengths 1,8,24,72), so there is no dynamics-preserving bijection **[checked]**.
  - PROVED-IN-PAPER: A^24 mod 27 = I+9B with B=[[1,1],[1,2]] **[checked]**. The return map z→z+Bx mod 3 gives phase/invariant coordinates (72 primitive fibers of three 3-cycles; 9 fibers of fixed points). An unknown constant measurement offset e is unobservable.
  - INTERPRETIVE: a functional analogue of representation versus its production, "not a derivation of phenomenal consciousness."
  - DESIGN: ΩREFLEX enhancement (hypothesis registry, observational equivalence, information-gain test selection, independent anchors, explicit epistemic closure).
- **Limitations stated:** the observation family is chosen. Costs count readings only. No noisy-prior optimality. The controller is supplied rather than derived. There is no native anchor for s and r. Author execution is not independent replay. A prior-art audit is outstanding. No empirical claim is made.
- **Cross-refs:** CB-705, CB096, CB577, CB697. Five JS witnesses in `records/instruments/preservation/` (metzinger_observation_replay.js, omega_reflex_*.js) and five proposals in `records/cobuilder/proposals/`.
- **Reviewer notes:** The mathematics is standard (observability, structural identifiability, prefix codes), and the paper says so. The status line is internally inconsistent: the header cites CB-705 correction requests, while §12 says no Claude receipt was present. This suggests the header was updated after the body was written, and it is unclear whether the corrections were applied. The "necessary and sufficient" four-setting theorem is necessary-by-counting plus sufficient-by-enumeration. That is sound, but it is scoped to "complete-cycle" settings. The interpretive claims are appropriately hedged.

### A2. `records/papers/drafts/OMEGA42-P0003.md`
- **Title:** "The Privacy of Being — Consciousness, quantum information and the mathematical Aperture of Ω42." Register id OMEGA42-P0003, v0.2, **DRAFT**. Co-Builder verification: **Not yet**. Peer review: Not yet. Public release permitted under the Originator's standing authorization. Source CB-518.
- **Domain:** finite quantum information (discrete Weyl–Heisenberg / quantum cat map), compared with an information-based theory of consciousness (D'Ariano & Faggin 2022).
- **Core objects:** d=3^k, R=Z/d. A=[[0,1],[1,1]], M=A²=[[1,1],[1,2]]. Weyl operators D(a,b)=ω^{ab/2}X^aZ^b. The unitary V (square of the antiunitary lift PFK) sends D(s)→D(Ms). Settings: evolve by V^t and measure in the computational basis. The accessible label set is S_k=∪_t R·M^{−t}e₂.
- **Main statements:**
  - PROVED-IN-PAPER (QIA-02): the "half-accessibility theorem," |S_k|=(9^k+1)/2 operator dimensions. The invisible traceless dimension is (9^k−1)/2. Supporting facts in the proof:
    - A^8=I+3C with C=[[4,7],[7,11]] **[checked]**.
    - ord A = 8·3^(k−1).
    - The M-orbit of the line Re₂ has 2·3^(k−1) of the 4·3^(k−1) projective lines **[k=1 value 5 checked]**.
  - COMPUTED: the table of depths 1–6, with ranks 5, 41, 365, 3281, 29525, 265721. At d=9 the cumulative ranks are 9,17,23,29,35,41 and then plateau. Numerical residuals are about 1e−13.
  - COMPUTED/PROVED: the mixed states ρ± = I/9 ± (X+X†)/36 have trace distance 0.3199 but identical measured statistics.
  - PROVED-IN-PAPER (QIA-04): the Fourier states |f_l⟩ give p(j|t)=1/d for every setting.
  - PROVED-IN-PAPER (QIA-05): A maps S_k to its complement (A S_k ∩ S_k = {0}, union R²). The complementary commuting-Weyl measurements complete tomography (12 line settings at d=9). No antiunitary needs to be implemented.
  - INTERPRETIVE (QIA-06): the relation to Faggin's "privacy of experience" and to the Ω42 Aperture. The paper explicitly says "no numerical identification with 1/7."
  - DESIGN: the ΩQIA diagnostic, which separates contingent ignorance, structural invisibility and intrinsic quantum restriction.
- **Limitations stated:** "Privacy" is relative to the measurement family and disappears with Fourier measurement. The 50% result is specific to this law and these measurements. Exact probabilities assume repeated preparation. There is no independent execution receipt and no formal SR-CAS. Prior art (projective ring geometry, Planat–Baboin) must be compared. MUB constructions over finite fields differ.
- **Cross-refs:** MF-100, MF-178, MF-179, MF-185, MF-186, MF-187; CB518; `records/instrument_library/omega_qia_depth_cb518.py`; P0004 and P0008 cite it.
- **Reviewer notes:** The core theorem is plausible and consistent with known projective-line counts over Z/3^k. It is also consistent with P0006, where the A-orbit is all 4·3^(k−1) lines, so the M=A² orbit is half. One proof sentence is garbled ("M^t+I need not be inverted; instead M^t−I is invertible modulo 3"), but the intended argument works. The title and abstract invoke "consciousness" and "privacy of being," but the content is restricted tomography. The paper itself disclaims the inference, so the overreach is confined to framing.

### A3. `records/papers/drafts/OMEGA42-P0004.md`
- **Title:** "Beyond the Interface — Donald Hoffman's theory of perception and the mathematical architecture of Ω42." OMEGA42-P0004, v0.1, **DRAFT**. Co-Builder verification: **Not yet**. Source CB-519.
- **Domain:** finite observation/prediction and information theory, compared with interface theory of perception and conscious realism.
- **Core objects:** d=3^k, W=(Z/d)², uniform prior, T(a,b)=(b,a+b). Perceptual kernels P_A(x)=a mod q and P_B(x)=b mod q, with q=3^m. Task: predict the next first coordinate. Hoffman–Prakash agent kernels P, D, A. Partition-averaging idempotents E.
- **Main statements:**
  - PROVED-IN-PAPER + COMPUTED (H01): two channels with equal entropy (log₂q) have optimal one-shot reward 1/q versus 1. Enumeration at k=1..4 gives 1/3, 1/9, 1/27, 1/81 versus 1.
  - PROVED-IN-PAPER (H02): two successive observations determine the reduced state and leave 3^(2(k−m)) lifts. Further passive observations add nothing. The projected sequence Y obeys Y_{t+2}=Y_t+Y_{t+1} and is not first-order Markov: H(Y_{t+1}|Y_t)=log₂q while H(Y_{t+1}|Y_t,Y_{t−1})=0. The minimal predictive state has q² values.
  - PROVED-IN-PAPER (H03): the Fibonacci permutation realizes the P·D·L kernel factorization. Complementary observers give I(a;b)=0 and joint entropy 2log₂d. For the averaging projection E, E²=E with rank equal to the number of blocks. The orbit partition at d=9 has rank 5. The orbit projection commutes with T, while coordinate projection generally does not.
  - INTERPRETIVE (H04): the relation to interface theory and conscious realism.
  - DESIGN: an "interface adequacy diagnostic."
- **Limitations stated:** This is not an evolutionary game or a replication of Fitness-Beats-Truth, since both channels reveal true coordinates. There is no qualia or spacetime deduction. The results are standard hidden-state reasoning. There is no independent review, and an overlap audit is owed.
- **Cross-refs:** P0003, CB518, `omega_hoffman_cb519.py`.
- **Reviewer notes:** The paper is accurate and modest. The mathematics is textbook-level and the paper says so. The "aperture theorem" (two observations give the reduced state, with 9^(k−j) lifts) is restated in P0008 and P0017, so these papers duplicate each other.

### A4. `records/papers/drafts/OMEGA42-P0006.md`
- **Title:** "Ω42-P0006 — The Whole Within the Part: Karl Pribram's holonomic theory and spectral accessibility in Ω42." OMEGA42-P0006, v0.1, **DRAFT**. Co-Builder verification: **Not yet**. Sources CB-521, CB-541. Public release under CB538.
- **Domain:** discrete Fourier analysis on (Z/3^k)², compared with holonomic brain theory.
- **Core objects:** n=3^k, W=(Z/n)². Unitary DFT Ff(ξ)=n^{−1}Σ f(x)e^{−2πiξ·x/n}. U_A f(x)=f(A^{−1}x). Free cyclic lines.
- **Main statements:**
  - PROVED-IN-PAPER (P6.1, P6.2):
    - A singleton's Fourier magnitude is uniform (1/n), so magnitude alone cannot locate it.
    - Two phases (at e₁ and e₂) locate a singleton.
    - m Fourier samples of an arbitrary signal leave nullity n²−m.
    - Covariance: F(U_A f)(ξ)=Ff(A^Tξ).
  - PROVED-IN-PAPER (P6.3): the first return of the line ⟨e₁⟩ under A is at 4·3^(k−1), which equals the number of free cyclic lines (n²−(n/3)²)/(n−n/3) **[checked]**. A therefore visits every primitive line.
  - COMPUTED (P6.4, recovered from CB521 and not rerun):
    - Residuals 2.3e−15 and 1.0e−14.
    - Line settings 4, 12, 36, 108 cover 9, 81, 729, 6561 frequencies.
    - Cumulative ranks at depth 2 are 9,17,25,…,81.
  - INTERPRETIVE (P6.5): the holonomic comparison.
  - DESIGN (P6.6): spectral observation and compression tools for PenTOME.
- **Limitations stated:** no neural data, no optical holography and no claim about consciousness. Source hashes are not computed. Independent reproduction is pending.
- **Cross-refs:** CB521, CB541, CB518, MF168, MF169, MF190, `omega_pribram_cb521.py`.
- **Reviewer notes:** The line-schedule result complements P0003 (A orbit = all lines; A² orbit = half). The two cumulative-rank sequences differ (P0006 rises 9,17,25,…; P0003 rises 9,17,23,…) because P0006 uses the full A schedule and P0003 uses A². This is consistent, not contradictory. The Fourier results are standard mathematics.

### A5. `records/papers/drafts/OMEGA42-P0008.md`
- **Title:** "Ω42-P0008 — Towards a Mathematical Architecture of Consciousness." OMEGA42-P0008, v0.1, **DRAFT**. Co-Builder verification: **Not yet**. Sources CB-543, CB-628.
- **Domain:** a synthesis of the comparative consciousness studies P0003–P0007 plus finite identifiability.
- **Core objects:** a six-layer framework (underlying state, transformation, individuation, observation, reconstruction, model-based comprehension). W_k, with observation y_t = first coordinate of A^t x mod q=3^j.
- **Main statements:**
  - INTERPRETIVE (P8.3): the six-layer comparative synthesis of P0003 (Faggin/D'Ariano), P0004 (Hoffman), P0005 (Kastrup), P0006 (Pribram) and P0007 (Bohm).
  - PROVED-IN-PAPER (P8.1; restated from P0004): q² history classes of size 9^(k−j), with conditional entropy 2(k−j)log₂3.
  - COMPUTED: a fresh census at all ten (k,j) pairs with k≤4 (JS, not the Python witness).
  - PROVED-IN-PAPER (P8.2): observing one orbit fully cannot identify the global law. The rival construction inverts a different cycle. At k=2 the training orbit is the 24-cycle of (2,5), and the reversed orbit is the 8-cycle of (3,6) **[8-cycle checked]**. The rival agrees on training and differs on all 8 held-out states. A linear-class law is identifiable from two inputs whose determinant is a unit.
  - DESIGN (P8.4): a "Structural Accessibility Audit," with comprehension defined as generative compression plus held-out prediction.
  - COMPUTED (P8.5): the CB542 witness translated to JS.
  - COMPUTED (CB628 addendum): a scalar path decoder on a 729-vertex fused graph with 24 phases, minimum distance 1872 and ambiguity at 936 coordinated errors. A matched alternative recurrence ties Fibonacci.
- **Limitations stated:** these are comparative analogues, not equivalences. The external bibliography was not freshly checked. The Python source was not executed. The CB628 replay is pending.
- **Cross-refs:** P0003–P0007, P0009, P0016, CB523, CB542, CB628.
- **Reviewer notes:** In P8.2 the construction says "choose a different orbit of length at least two" and replace it by its inverse. For a 2-cycle the inverse equals the cycle, so the rival would be identical. The condition should be length ≥3 (the worked 8-cycle example is fine). The title promises an "architecture of consciousness," but the content is observability. The paper's disclaimers mitigate this. P8.1 duplicates P0004 and P0017.

### A6. `records/papers/drafts/OMEGA42-P0017.md`
- **Title:** "The Operationalised Thought Experiment — A mathematical investigation of existence through human imagination and artificial intelligence." OMEGA42-P0017, v0.1, **DRAFT**. Ratification: null. The foundational framing (CB589) was ratified by the Originator on 15 Dec 2026. Co-Builder verification: **Not yet**. Sources CB-547, -549, -587, -588, -589, -590.
- **Domain:** methodology and philosophy of science (thought experiments, models), with an AI research-method design.
- **Core objects:**
  - Canonical world W=(Z/9)² with T=A. Orbit census 1+8+24+24+24 **[checked]**. A^12=−I, A^24=I. Depth tower W_k with period 8·3^(k−1).
  - Norm N(a,b)=a²+ab−b².
  - Premise F02 (the canonical world is the entire stipulated domain).
  - Five kinds of explanatory power: deductive, generative, structural, heuristic, empirical.
- **Main statements:**
  - PROVED-IN-PAPER: N(Tx)=−N(x), so N² is invariant. For the seed (2,5), N=−11 and N²≡4 mod 9 **[checked]**.
  - PROVED-IN-PAPER: the observation a mod 3 leaves fibers of 9 lifts forever, with entropy log₂9.
  - PROVED-IN-PAPER (§6 "formal boundary on transfer"): if f:X→W is injective and f∘U=T∘f, then U^24=id and |X|≤81. So no aperiodic or infinite target embeds faithfully.
  - INTERPRETIVE: Ω42 is "a continuing mathematical thought experiment rather than a single established theory of nature." It has the "recursive enrichment" research cycle, and its outcomes are asymmetric (the method may be valuable even if the physical conjecture fails).
  - DESIGN:
    - The research cycle (question → prior work → declared model → alternatives → witness → verification → preservation → assimilation).
    - A five-arm evaluation (A ordinary AI; B reference material; C structured methodology; D rival-generator architecture; E PenTOME).
    - Institutional roles (Core, Companion, Philosophy, PenTOME, Scientific Appendix).
  - Also reported: the selection research CB396–399/F34 ("minimum hyperbolic growth selects the Fibonacci characteristic polynomial… P5 selects the least qualifying prime, 3"). This is restated as conditional selection.
- **Limitations stated:** the premise is not empirical. No matched AI trial has been run. The combination is unusual but not established as unprecedented. A prior-art review is needed. Digital roots are signatures, not evidence.
- **Cross-refs:** CB589, CB547, CB549, CB587, CB588, CB396–400, CB167, CB580–585, P0016; ΩQUERY, ΩSTRATEGY, AT.PLAN, IE.PLAN, KV.RELEVANCE; docs/VISION.md, PHILOSOPHY_OF_BEING.md.
- **Reviewer notes:** This is the clearest methodological statement of the program and is foundational for a consolidated paper. The §6 obstruction is elementary but well stated. Its five-arm design (A–E) differs in composition from P0020's four configurations and P0025's five arms (A ordinary, B generic structured, C earlier PenTOME, D fused, E philosophy-enriched). The evaluation arms are inconsistent across papers and need reconciliation. The kernel statements are duplicated in P0020 and P0025.

### A7. `records/papers/drafts/OMEGA42-P0019.md`
- **Title:** "Existence in Relationship — Unity, Difference and the Architecture of Possibility." OMEGA42-P0019, v0.1, **DRAFT**. Ratified by the Originator as the fourth philosophical movement (CB616, 16 Dec 2026). Co-Builder verification: **Partial** ("Mathematical anchors checked by Claude (CB-625)").
- **Domain:** philosophy, ethics and practical reflection, anchored by finite-field and affine-geometry facts.
- **Core objects:**
  - K=F_729 and H=⟨φ,g⟩ of order 104. Invariant relation R(x,y)=(y−x)^104 under x→hx+b with h∈H **[checked: h^104=1]**.
  - Construct Banks A and B.
  - AG(2,27): 729 points, 28 directions, 756 lines.
  - Penrose subdivision triangles.
  - Reflective decision framework (Being, Becoming, Relationship, Organisation, Possibility, Meaning, Reflection).
  - "The Striker": the human chooser.
- **Main statements:**
  - INTERPRETIVE (most of the paper): identity through transformation, unity without uniformity, possibility and agency, suffering, individuality, intermediaries, consciousness and wisdom. Each mathematical anchor is paired with an explicit "this is a metaphor" disclaimer.
  - PROVED / COMPUTED (cited from CB records):
    - The CB608 obstruction: an affine-invariant nonempty graph has degree ≥104.
    - Reachability menus reach 8, 26, 104 and 729.
    - Bank reductions: B has 26 signed vectors, 15 distinct mod 9 and 26 mod 27; A has 19 distinct mod 9.
    - AG(2,27) has 702·756=530712 ordered pairs **[checked]**. There are 7 classes of 4 directions with "composition counts 31/12/16" (31 and 12 match SRG λ and μ for 4 parallel classes; the "16" is unexplained).
    - CB613: transit through 1597 triangles raises connected pairs from 189063 to 265356.
    - CB612: classification 17.94% versus a square-grid control at 20.50%.
  - DESIGN: the seven-step reflective decision framework, with worked examples (career, sibling care, finances, education, loneliness, grief, community water).
- **Limitations stated:** these are metaphors, not mathematical accounts of personality. The framework is not a validated decision aid or psychology. There is no literature survey. The source review is partial.
- **Cross-refs:** P0017, P0018, CB490, CB491, CB602–605, CB608–615, CB625, CB627; THE_GARDEN_OF_POSSIBILITIES.md; MEANINGFUL_EXISTENCE.md.
- **Reviewer notes:** The paper carefully separates mathematics from interpretation. The mathematical anchors serve rhetorically, not as evidence for the human claims. The "16" in the composition counts needs a definition. The CB612 negative finding (Penrose weaker than square-grid control) is honestly retained. The CB627 addendum says CB625 found the signal was an address-order artefact.

### A8. `records/papers/drafts/OMEGA42-P0020.md`
- **Title:** "PenTOME — An Integrated Architecture of Mathematical Investigation." OMEGA42-P0020, v0.1, **DRAFT**, technical manuscript candidate. Ratification: null. Co-Builder verification: **Partial** ("Mathematical claims checked by Claude (CB-625)"). There are addenda CB618, CB627, CB628, CB629, CB658 and CB659 and an editorial revision on 23 Dec 2026 ("aligned with CB-770").
- **Domain:** AI research architecture plus the supporting finite mathematics.
- **Core objects:**
  - Kernel A, W_k, N. Typed Construct fusion F_(3^6) ⊃ F9, F27, with H of order lcm(8,26)=104 and 7 cosets.
  - Penrose population matrix [[2,1],[1,1]], conjugate to A².
  - Relational consistency (cycle sums of edge labels in Z/m).
  - ΩQUERY, ΩSTRATEGY, ΩREFLEX, the Geometry of Questions.
  - The Navigator, the Striker, routing.
  - CB524 runtime with 19 operations.
- **Main statements:**
  - PROVED-IN-PAPER:
    - A label system is consistent iff every fundamental cycle sums to zero, giving m^c solutions.
    - The minimum Hamming distance of the gradient code equals the graph's edge connectivity.
    - For observations at times 0 and t, the fibers have size gcd(F_t,3^k). Full recovery holds iff 4∤t.
    - For T_d, d is recovered up to a coset, and uniquely iff gcd(a,b,m)=1.
    - Additive control reaches any target in two steps (24/81 by passive evolution versus 81/81 with control at m=9).
    - Affine invariance forces degree divisible by 104.
  - COMPUTED (historical):
    - CB486 single-edge repairs: Penrose 4424 unique/112 ambiguous, square 4472/80, random 3336/960/240. The paper notes "Square slightly outperformed Penrose."
    - CB493: 233/233 centroid recovery with at most 8 versus 9 queries.
    - CB617: 21 Lens blocks, 20 exact duplicates.
    - CB618: 19,680 inputs; 75% of phases fully identify the state.
    - CB625/627: SRG(729,104,31,12), edge connectivity 104, 75,712 certified paths, temporal distance d(S)=|S|−max_j n_j, with 1872 at 24 phases.
    - CB628 decoder (Fibonacci D=1872; swap 1248; shear 1664; coefficient-2 recurrence 1872, which ties Fibonacci).
    - CB629: all 728 targets correct at 935 errors and ambiguous at 936.
    - CB659: 19/19 routes and 9/9 regression methods; adaptive 7 versus consecutive 9 (−22.22%).
  - DESIGN: the full architecture (routing, trace requirements, ERE, claim classes), a four-configuration qualification and ablation (ordinary, earlier, fused, philosophy-enriched, plus a length-matched generic control), and reflective guidance via the Choice Engine.
  - INTERPRETIVE: the "mathematical exoskeleton" (CB658).
- **Limitations stated:** text instructions do not guarantee compliance. There is no controlled trial. The fusion interface is not unique. Many open items remain (geometric certification, dispatcher regression, canonical rebuild). There is no geometry-specific or AI superiority claim.
- **Cross-refs:** P0017–P0019, P0024, CB486, CB492, CB493, CB524, CB597–601, CB606, CB608–611, CB617–629, CB339, CB655–659, CBX-1; ai/Omega42_TOME_Discovery_Extension.md and Research_Pack; research/papers/tome-technical/*.
- **Reviewer notes:** This is the central technical specification. It has accreted many dated addenda, so its status is layered. The evaluation-arm design differs from P0017 and P0025. The negative findings (square ≥ Penrose; an alternative recurrence ties Fibonacci at D=1872) should be preserved in consolidation. The claim "minimum Hamming distance equals edge connectivity" is correct for the unanchored potential-difference code.

### A9. `records/papers/drafts/OMEGA42-P0023.md`
- **Title:** "Beyond Penrose — The Complementary Geometries of Omega42." OMEGA42-P0023, v0.1, **DRAFT**. The Originator ratified the multi-geometric research direction (after CB639). Co-Builder verification: **Completed** ("Witnesses replayed and key results checked independently by Claude (CB-643)"). The CB640 and CB642 addenda are pending review.
- **Domain:** number theory (unramified quadratic 3-adic ring), finite dynamics, discrete geometry, topological data analysis and graph theory.
- **Core objects:**
  - R_k=Z[φ]/(3^k), with residue field F9. Multiplication by φ equals A. Norm N=a²+ab−b², with N(Ax)=−N(x).
  - Scalar units U_k, of order 2·3^(k−1). Projective quotient of 4·3^(k−1) points.
  - Quadratic map f_c(z)=z²+c.
  - Golden icosahedron (cyclic permutations of (0,±1,±φ)).
  - Landmark distance code C_S, with D(S)=|S|−max|S∩E_xy|.
  - Vietoris–Rips persistence.
  - Projective tree/ultrametric.
  - Target-directed selection distance D_g.
- **Main statements:**
  - PROVED-IN-PAPER Theorem 1 (direction–norm complementarity): primitive x and y with equal direction and norm satisfy y=±x. The norm and direction together have I(P;N)=1 bit and H(X|P,N)=1 bit, and one orientation bit resolves the sign **[counts checked]**. CB635 tested 59,048 instances.
  - COMPUTED (CB636, 66,429 instances): maximum periods 3, 24, 72, 216, 648 and maximum transients 4, 4, 4, 5, 7 at depths 1–5.
  - PROVED-IN-PAPER Theorem 2: the square map has S_k = 1+4Σ_{v=0}^{⌊(k−1)/2⌋}9^(k−2v−1) outputs, root fibers of size 2·9^v, and lim S_k/9^k = 9/20 **[checked k=1,2 and limit]**. Image sizes are 5, 37, 329, 2953, 26573.
  - PROVED-IN-PAPER Theorem 3: (z², (z+h)²) determine z iff h is a unit. This is standard polarization. "No unique golden advantage."
  - COMPUTED / PROVED (CB637):
    - Icosahedral squared distances are 4 (30 pairs), 4+4φ (30) and 8+4φ (6) **[checked]**.
    - There are 120 automorphisms. The proper-rotation orders are {1:1, 2:15, 3:20, 5:24}, and the improper orders are {2:16, 6:20, 10:24} **[checked]**.
    - There is no element of order 12, so no identification of the 12 mod-9 projective directions with icosahedron vertices intertwines the dynamics (an obstruction).
  - COMPUTED: 1,053,003 landmark subsets, corrected from 1,053,261. Full distances are 2, 4, 2, 8, 16. At nine references the icosahedron reaches 5 and the dodecahedron 7.
  - COMPUTED (CB638): the H1 bar of a cycle C_n is [1,⌈n/3⌉). A shortcut splits it. The icosahedron has an H2 bar [1,2); the dodecahedron has 11 H1 bars. "Polyhedral duality therefore does not ensure Rips-persistence equivalence."
  - PROVED-IN-PAPER: the projective ultrametric gives β₀(r)=4·3^(k−r−1) and no positive homology.
  - PROVED-IN-PAPER Theorem 4: the projective reduction tree's leaf metric is exactly half the tree-path metric. The tree has 2·3^k−1 vertices **[checked]**. CB639 checked 530,712 leaf-pair instances (summed over depths 1–6 **[checked]**). The paper itself warns that equality with the AG(2,27) ordered-pair count is coincidental.
  - INTERPRETIVE / DESIGN (§11): positive geometry, Flower of Life, Vesica Piscis (overlap r²(2π/3−√3/2) ≈ 39.10% **[checked]**) and the Sephirot are treated as comparisons only, not qualified lenses.
  - DESIGN (§12): the typed lens contract and routing table.
  - PROVED + COMPUTED (CB640): D_g≥2e+s+1 as a weighted covering formulation, with 426 subsets over 8 tasks.
  - PROVED + COMPUTED (CB642): for equal-budget full-state targets the extra geometric channels give **no advantage**; the bound is ⌊3n/4⌋, attained by four linear directions. Restricted complementarity (square plus orientation) is retained.
- **Limitations stated:** the finite quotient does not reproduce the topological Hopf fibration. The model is not the complex Mandelbrot set. There is no universal geometry advantage, no runtime advantage over a trie and no qualified runtime. A literature audit is outstanding.
- **Cross-refs:** CB202, CB229, CB329, CB394, CB563, CB565, CB608, CB609, CB625, CB634–643; P0011, P0013, P0017, P0018, P0020, P0022; JS witnesses cb634–cb642 with listed hashes; positive-geometry arXiv refs.
- **Reviewer notes:** This is mathematically the richest paper in the batch, and its spot-checked claims are correct. Its strong negative results (CB642 no-advantage, icosahedral obstruction, no golden-specific advantage) should be carried into consolidation. The sentence "W=(Z/9Z)^2 … identified with R_2 additively" is valid, and the paper correctly warns that F9² ≠ (Z/9)². The phrase "Hopf-inspired" is analogical.

### A10. `records/papers/drafts/OMEGA42-P0025.md`
- **Title:** "Ω42-P0025 — PenTOME: The Mathematical Enhancement of Artificial Intelligence." OMEGA42-P0025, v0.1, **DRAFT**. Ratification: null. Co-Builder verification: **Not yet**. A full manuscript review was requested in CB660. Antecedent components were reviewed by Claude in CB625, CB643 and CB655.
- **Domain:** AI augmentation architecture and evaluation, with finite-ring inverse problems and coding theory.
- **Core objects:**
  - Host H and baseline repertoire B(H). Available instruments I_n(H), with C_n(H)=B(H)∪I_n(H).
  - Three kinds of enhancement (capability, methodological, performance).
  - 18 functional capability families.
  - 19 CB524 operation keys (10 native, 5 shared, 4 assimilation).
  - R_k=Z[φ]/3^k. Channel menu Q0=z², Q1=(z+1)², and an orientation probe.
  - Joint observation code D_k(x,y) and residual distance R_{k,A}(b).
  - Paired accuracy difference Δ=(n10−n01)/N, and an eight-dimensional dashboard.
- **Main statements:**
  - PROVED-IN-PAPER (A1): conditional repertoire nesting. If P_n ⊆ P_{n+1}, then inf L over P_{n+1} ≤ inf L over P_n. This is an "opportunity bound," explicitly not realized accuracy.
  - COMPUTED / PROVED (A4):
    - CB163: 49 versus 81 classes (+65.31%) **[checked]**.
    - CB659: 9 versus 7 queries (−22.22%).
    - CB649/651: C_fixed=12e+6s+6 and C_adaptive=6e+3s+4, giving 18→10 (−44.44%) and 24→13 (−45.83%) **[checked]**.
    - CB585: 28,185 versus 25,251 (−10.41%) **[checked]**.
  - PROVED-IN-PAPER (A5, CB654): known polynomials are jointly injective at all depths iff they separate all 36 residue pairs of F9 and supply a unit derivative at each of the 9 residues (45 obligations). The proof uses Hensel lifting, explicitly not original. Results: 177/200 → 200/200 banks certified, and probes 966 → 342 (−64.60%) **[checked]**. Depth-6 speedups are about 4,667× locally and about 3,169× in Claude's replay. At depth 2 the scan is faster.
  - PROVED-IN-PAPER, proposed (A6):
    - CB656: d_k is nondecreasing for k≥2, with the guarantee d_2>2e+s. There are 3,240 state pairs **[checked]**.
    - CB657: the source-group criterion R_{2,A}(2t+u)>2e+s.
    - False-consensus control: raw majority 0/6,480 versus group-aware decoder 6,480/6,480.
    - 8/100 versus 89/100 certification.
    - 37/200 versus 92/200.
  - COMPUTED: CB593 literal reference closure, 2,542,095 → 843,896 code units (−66.80%) **[checked]**.
  - COMPUTED (A7, negative results): CB642 no geometry gain; CB625 address artefact; CB654 scan wins at depth 2; CB657 certified 0/100 for one group fault plus one symbol error.
  - DESIGN (A8):
    - The seven-step method.
    - A five-arm evaluation (A ordinary; B generic structured; C earlier PenTOME; D fused; E philosophy-enriched), with component and access ablations.
    - The enhancement dashboard.
  - EMPIRICAL-WORLD, unresolved (A9): the magnitude of actual AI enhancement. "No controlled model result; no claim of superiority."
  - INTERPRETIVE / speculative (A10): applications to science, engineering, education, collective intelligence and recursive instrument development.
- **Limitations stated:** the ratios measure different resources and must not be averaged into an "intelligence-enhancement percentage." Receipts are not correctness proofs. There is no model-level comparison, and compliance is not guaranteed. The paper lists explicit falsification conditions.
- **Cross-refs:** P0020–P0024; CB163, CB524, CB585, CB593, CB619, CB625, CB642, CB643, CB649–660, CB339, CB606, CBX-1; preserved witnesses cb654/656/657/659, with SHA256 hashes listed.
- **Reviewer notes:**
  - The title ("Mathematical Enhancement of Artificial Intelligence") and abstract ("demonstrate improvements") lean stronger than the evidence. All gains are against self-chosen algorithmic baselines on synthetic tasks, not AI-versus-AI measurements. The body states this clearly.
  - The central thesis "the ability to create an instrument is not the same as possessing one" is a reasonable design argument.
  - The paper mixes AGREED (CB655-reviewed) and PROPOSED results in a single results table, and the status column must be preserved.
  - The five-arm composition conflicts with P0017's arms.
  - The CB654 criterion's necessity argument (P(x+3^(k−1)) ≡ P(x) when P′(x) is a nonunit) is correct for k≥2.

### A11. `records/papers/drafts/OMEGASL_GEOMETRY_OF_MEANING.md`
- **Title:** "OmegaSL — The Geometry of Meaning: Structural fidelity, authenticated knowledge and universal AI communication." Living paper v1.0, 22 Dec 2026. Proposed extension of technical spec v0.4. **No register entry.**
- **Domain:** AI communication language and semantics (formal-language design).
- **Core objects:**
  - Native roots W_2: N=A, R=A^−1, X=A^12.
  - Fidelity D(E(m))~m under a declared equivalence.
  - Observation fibers.
  - Typed AST, NS0/NS2, loss ledger, ternary simplex transmission.
  - A proposed v0.5 "authentication object."
- **Main statements:**
  - COMPUTED: an adversarial scope test over 4-bit truth vectors and 16 masks (4096 cases). The naive rule makes 1040 false-equivalence assertions (25.390625%). The scoped rule makes 2816 decisions and 1280 abstentions with zero errors (68.75% coverage), abstaining on 240 true equivalences **[all checked analytically]**.
  - PROVED-IN-PAPER (informally): partial agreement does not prove equivalence; disagreement is a counterexample.
  - COMPUTED (prior, cited):
    - 12 pairs × 16 models with 46 negative-control disagreements.
    - Controlled translation: **0/6 unfamiliar paraphrases ("important failure")**.
    - 300/300 compositional results.
    - 288 guard checks and 10,240 dependency comparisons.
    - A knowledge graph of 751 nodes and 587 edges.
  - DESIGN: the v0.5 authentication-object profile, with W3C PROV-DM as the interoperability baseline.
- **Limitations stated:** this is a finite checker comparison, not a natural-language or AI trial, and it makes no claim of universal semantics.
- **Cross-refs:** Companion 214, Rule33, Tier I/II, CB752, ΩSPECTRUM, earlier specifications (indexed; original documents not reviewed).
- **Reviewer notes:** The test is a trivially correct property of abstention, and the paper scopes it as such. "Universal AI communication" in the subtitle overreaches the content. The note "native operations do not automatically implement logical negation" is a useful caution. The prose is compressed and terse.

### A12. `records/papers/drafts/OMEGASPECTRUM_II.md`
- **Title:** "ΩSPECTRUM II — The Geometry of Scientific Observation." Living paper v1.0, 22 Dec 2026. **No register entry.** Signed "Navigator GPT-6.2."
- **Domain:** finite linear algebra and experiment design.
- **Core objects:** M∈GL(2,Z/3^k), U=M², V=M³.
- **Main statements:**
  - PROVED-IN-PAPER: M=VU^−1. Coprime strides recover M via Bézout. Noncoprime strides recover only M^gcd.
  - COMPUTED: census for n=3, 9, 27 (total, squares, cubes, pairs, fails) gives 3: 48, 16, 32, 48, 0; 9: 3888, 1236, 288, 3888, 0; 27: 314928, 99936, 22896, 314928, 0 **[GL, square and cube counts independently recomputed and matched]**. |GL₂|=48·81^(k−1).
  - PROVED-IN-PAPER: two inputs forming an invertible basis recover a linear map. One primitive input leaves a stabilizer of n·φ(n) (54 at n=9) **[checked]**.
  - PROVED-IN-PAPER: a depth barrier. Measurements that factor through reduction recover only the reduced M.
  - DESIGN: an ΩAPERTURE experiment-design audit.
- **Limitations stated:** standard group algebra, not a new theorem. There is no physical bridge, and noise and scalar or nonlinear channels are untested.
- **Cross-refs:** Spectrum I, Resolution Hypothesis (A20).
- **Reviewer notes:** This is correct and elementary, and its status is honestly stated. The "pairs" column trivially equals the total because M determines (U,V); it measures nothing beyond that.

### A13. `records/papers/drafts/OMEGASPECTRUM_VI.md`
- **Title:** "ΩSPECTRUM VI — The Mathematics of Transduction." A retrospective one-paragraph filing, 22 Dec 2026. **No register entry.**
- **Domain:** reversible coupling and coding.
- **Core objects:** h(x) = the next ternary digit pair; receiver r∈F3². B(x,r)=(x,r+h(x)). F(x,r)=(Ax,r+h(x)), with an explicit inverse.
- **Main statements:**
  - PROVED-IN-PAPER: B and F are invertible. F preserves the source N², and B preserves N.
  - DESIGN: a four-symbol receiver using simplex code C(h) corrects one substitution. Common-source errors are not corrected.
- **Limitations stated:** h reads deeper digits (adopted, not a native ring law). There is no energy claim and no exhaustive census.
- **Cross-refs:** CB327, CB329.
- **Reviewer notes:** This is a stub. "B preserves N" is trivial because B leaves x unchanged. Its content is subsumed by ΩSPECTRUM VII.

### A14. `records/papers/drafts/OMEGASPECTRUM_VII.md`
- **Title:** "ΩSPECTRUM VII — Geometry as the Carrier of Information." Living paper v1.0, 22 Dec 2026. **No register entry.**
- **Domain:** finite dynamics on the depth tower and information embedding.
- **Core objects:** primitive shallow orbit period P=8·3^(k−1). The 9 lifts lie in 3 deep orbits of period 3P. Deep orbits are labeled l and blocks h. The permutation is G(l,h,i)=(l,h,(i+2(3l+h)) mod P).
- **Main statements:**
  - PROVED-IN-PAPER: G is invertible. An even phase shift preserves N mod 3^(k+1) and deep-orbit membership.
  - PROVED-IN-PAPER: the hidden label s=3l+h is recoverable from (j−i) mod P iff P≥18 (k≥2). At k=1 there are only 4 distinct outputs **[checked]**.
  - COMPUTED: k=1..4 with P=8, 24, 72, 216; states 72, 648, 5832, 52488 (total 59,040); zero failures; distinct outputs 4, 9, 9, 9.
- **Limitations stated:** "Native A alone cannot do this." G reads hidden labels, relies on chosen aligned origins, and is neither canonical nor local. It is not projection-compatible. The initial phase must be known externally. There is no noise test.
- **Cross-refs:** VI, CB329.
- **Reviewer notes:** The result is correct but constructed. G is an engineered permutation, not a dynamical discovery, and the paper says so. The title's claim that geometry is "the carrier of information" is interpretive.

### A15. `records/papers/drafts/OMEGAUNIVERSAL_XII_XIII.md`
- **Title:** "ΩUNIVERSAL XII–XIII — Statistical mechanics and arrow of time." 22 Dec 2026. **No register entry.**
- **Domain:** finite dynamics and information-theoretic entropy, offered as a physics analogy.
- **Core objects:** native A (bijective); depth projection π; closure C (replace the conditional second-coordinate distribution with a uniform one).
- **Main statements:**
  - PROVED-IN-PAPER: bijective A preserves entropy, and finite recurrence precludes a strictly monotone state function. There is no native arrow of time. Projected entropy under passive observation is periodic.
  - PROVED-IN-PAPER: C raises entropy by log₂q−H(B|A)≥0. C∘A applied twice sends any distribution to uniform; for a point mass the entropies are 0, log₂q, 2log₂q **[checked]**. The same two-step result holds for A^−1. "Observer update schedule supplies asymmetry, not A."
  - COMPUTED: q=3, 9, 27, 81 (7,380 states) **[sum checked]**. Values at q=9 are 0, 3.169925, 6.33985.
  - DESIGN: PenTOME should distinguish fine state, readout, conditioning and closure.
  - INTERPRETIVE: the arrow of time comes from coarse-graining, which is the standard coarse-graining account.
- **Limitations stated:** the paper makes no identification of C with physical heat or entropy production, and no physical arrow claim. Independent verification is requested.
- **Cross-refs:** X–XI.
- **Reviewer notes:** The text says the reverse direction "equilibrates after at most three steps," then corrects itself to "actually two steps" in the same paragraph. The draft should be cleaned. The mathematics is correct and standard (coarse-graining entropy increase). An inline JS snippet is embedded.

### A16. `records/papers/drafts/OMEGAUNIVERSAL_XL_XLI.md`
- **Title:** "ΩUNIVERSAL XL–XLI — Local and global coherence." 22 Dec 2026. **No register entry.**
- **Domain:** combinatorial constraint satisfaction, cycle/cohomology lifting, and an analogy for social coordination.
- **Core objects:** two squares sharing an edge. Local Pareto candidates N, P, R (from earlier papers XXXVIII–XXXIX). Edge adjustments t∈{−1,0,1}. Coarse phase field with period P. Lift equation h_v−h_u=t_e+n_e mod 3.
- **Main statements:**
  - COMPUTED: compatibility matrices over 11×11 candidate pairs. Same-sign [9,12,0],[12,9,3],[0,3,0]; opposite-sign [10,9,1],[9,18,0],[1,0,1]. The pair of reversal optima is infeasible for same-sign faces. "Local feasibility does not imply joint feasibility."
  - PROVED-IN-PAPER: on a simply connected square complex, face closure mod 3 implies a global lift, with exactly 3 lifts per connected component. On a torus, noncontractible cycles must also be checked. The proof is by path integration (standard H¹ reasoning).
  - DESIGN: extend CFI with interface contracts, cycle consistency and minimal conflict witnesses. Pilot against ordinary AI.
  - INTERPRETIVE: human-flourishing reading (local autonomy, rights as hard constraints, consent).
- **Limitations stated:** no native dynamics, no universal social law and no proven superiority. Historical reconciliation is pending.
- **Cross-refs:** XXXVIII–XXXIX, XXX–XXXI, CFI; opening heads listed.
- **Reviewer notes:** The paper depends on undefined objects (objective B, the "11 local Pareto candidates") from antecedent papers not in this batch, so it cannot be followed standalone. The counts were not independently verified (the embedded JS was not run, per the rules). The lifting theorem is standard cocycle/coboundary theory. The social interpretation is an analogy.

### A17. `records/papers/drafts/OMEGAUNIVERSAL_XXVI_XXVII.md`
- **Title:** "ΩUNIVERSAL XXVI–XXVII — Emergent structure and stability." 22 Dec 2026. **No register entry.**
- **Domain:** combinatorics and statistical-mechanics-style models (13-state clock/Potts model on a cycle).
- **Core objects:** labels in Z13 on C_n. Energy E=JW, where W counts unequal adjacent pairs. Wall differences d_i with Σd_i=0.
- **Main statements:**
  - PROVED-IN-PAPER: N(n,w)=C(n,w)(12^w+12(−1)^w), via the trace of (J−I)^w. A single wall is impossible, so the gap is 2J **[n=3 histogram and formula checked]**.
  - PROVED-IN-PAPER: a strict single-site decrease is possible iff the label differs from both neighbors. Nonuniform weak minima have all runs ≥2 and are not strict; neutral moves can remove domains, so there is no barrier. Any wall differences summing to 0 lift to exactly 13 assignments. Individual wall charge is not invariant, so there is no topological protection.
  - COMPUTED: n=3..5, with 402,051 configurations. Weak minima are 13, 325 (312 nonuniform; **[n=4 checked]**) and 793.
  - DESIGN: a "stability provenance" checklist.
- **Limitations stated:** "not physical mass." There is no autonomous relaxation claim and no independent verification.
- **Cross-refs:** XXIV–XXV, XX–XXI, Arithmetic Architecture of Matter v1.1, CB638.
- **Reviewer notes:** These are standard Potts-on-a-cycle results (the chromatic polynomial of a cycle). The paper is correct and modest. Physics-flavored vocabulary ("gap," "confinement," "charge") is used analogically and disclaimed.

### A18. `records/papers/drafts/OMEGA_NATIVE_INTELLIGENCE.md`
- **Title:** "ΩNATIVE — Intelligence from First Principles." v0.2, 23 Dec 2026, a living candidate manuscript. **No register entry.** Independent review pending.
- **Domain:** AI architecture (a native finite inference engine that needs no language model at runtime).
- **Core objects:** W_k, P_k=8·3^(k−1). The candidate set C(E)={x : e₁ᵀA^j x=v for all observations}. A minimax query choice.
- **Main statements:**
  - PROVED-IN-PAPER: intersection updating is order-independent, idempotent and monotone. Phases 0 and 1 separate any two states, so minimax strictly reduces the worst case until identification. An empty set cannot be repaired by adding constraints.
  - COMPUTED: all 819 states at depths 1–3 are recovered **[sum checked]**. An inconsistency case is detected. There is a witness at commit 13b70880.
  - COMPUTED (cited, not all uploaded): ΩNATIVE VIII–XI (39 fixtures and 20,439 observations; 822 cut cases; 24 configurations; X's 4,096 merge cases have no uploaded source).
  - PROVED (stated): balanced partition gives a maximum load of ⌈9^k/m⌉.
  - DESIGN: future layers ΩATLAS, ΩWEB, ΩLINGUA, ΩTUNE, ΩNEUTRAL and ΩGENESIS, plus a six-arm ΩCOGNITION trial (ordinary, structured, sham, authentic PenTOME, equivalent tools, PenTOME+native tools).
  - INTERPRETIVE: the long-term goal of an "independent mathematical research engine."
- **Limitations stated:** this is brute-force enumeration with no performance advantage, and not general AI. It has no language, memory or law learning. Self-report is not cognition.
- **Cross-refs:** P0021, ΩPROPAGATE, ΩADDRESS, OMEGA_OPEN_SUSTAINABILITY.md.
- **Reviewer notes:** The title "Intelligence from First Principles" overstates a brute-force constraint solver, though the body is candid. The six-arm ΩCOGNITION design adds yet another evaluation-arm variant (compare P0017, P0020 and P0025). The operations are conventional, and the paper says so ("no claim they follow uniquely from F02").

### A19. `records/papers/drafts/OMEGA_OPEN_SUSTAINABILITY.md`
- **Title:** "Ω42 — Open Mathematics, Sustainable Intelligence." v0.1, 23 Dec 2026, a candidate living strategy paper. **No register entry.** Review and ratification pending.
- **Domain:** governance, economics and institutional strategy.
- **Core objects:** existing LICENSES.md, PATENT_PLEDGE.md, COMMERCIAL.md, ENTITY.md, TRADEMARK.md and CERTIFICATION.md. A revenue sequence. A "reusable instrument economy B+Nd<Nc" (symbols undefined in the paper).
- **Main statements:**
  - DESIGN: free access to the mathematics, with charges for optional services only. The revenue sequence runs supporters → workshops → managed workspaces → licensing. Certification is "never pay-to-pass." There is no sale of private readings and no sponsor veto. Rollout is planned in three 30-day stages.
  - COMPUTED (illustrative): revenue of R35,000 per month against R25,000 fixed costs and 20% variable costs gives a surplus of R3,000. Break-even is R31,250, a 50% revenue loss gives a deficit of R11,000, and the reserve is R150,000 **[all checked]**.
  - INTERPRETIVE: PenTOME, ΩNATIVE, ΩWEB and SR-CAS form an interoperable research infrastructure, "not monopoly or control of AI."
- **Limitations stated:** the figures are unvalidated assumptions. There have been no market interviews, legal opinion or pilots.
- **Cross-refs:** the governance documents above; Linux Foundation and Blender precedents.
- **Reviewer notes:** This is a non-mathematical strategy paper. The inequality "B+Nd<Nc" is undefined (presumably build cost plus N·distribution cost < N·custom-construction cost). It includes founder compensation as a cost line, with no personal details. It is relevant to a consolidated paper only as governance context.

### A20. `records/papers/drafts/THE_HIDDEN_ARCHITECTURE_OF_NATURE.md`
- **Title:** "The Hidden Architecture of Nature — The Ω42 Resolution Hypothesis." Living paper v1.0, 22 Dec 2026. **No register entry.** Signed "Navigator GPT-6.2."
- **Domain:** law identifiability on the depth tower, with a physics/biology context.
- **Core objects:** q=3^k, working mod 3q. A(a,b)=(b,a+b) and B(a,b)=(b,a+b+qa), with det B=−(1+q), a unit. Reduction π satisfies πA=πB=A_qπ. Sampling recurrence z_{t+2}=L_m z_{t+1}−(−1)^m z_t, with L_m=tr A^m.
- **Main statements:**
  - PROVED-IN-PAPER + COMPUTED: A and B have identical projected trajectories at every time, and their deep one-step outputs differ iff 3∤a (2/3 of states). Census k=1..5: 597,861 comparisons, 398,574 differences, and 0 shallow differences **[checked]**.
  - PROVED-IN-PAPER: any linear readout obeys the Fibonacci recurrence. Sampling every m steps gives coefficients (3,−1) at m=2 and (4,+1) at m=3 **[checked]**. Constant, invariant or nonlinear readouts can erase or violate the recurrence.
  - EMPIRICAL-WORLD (cited literature): Douady–Couder 1992 showed physical self-organization of Fibonacci phyllotaxis; Cooke 2006 discusses exceptions; Shipman et al. discuss how universal the patterns are. "Neither supports universal ontology."
  - CONJECTURE / INTERPRETIVE: the "Resolution Hypothesis," that nature's hidden architecture may be depth-hidden. The paper explicitly calls this a "mathematical possibility, not empirical universality."
  - DESIGN: an ΩAPERTURE law-identifiability audit.
- **Limitations stated:** physical resolution is not identified with 3-adic depth. A physical bridge and a discriminating prediction are required. No post hoc numerology.
- **Cross-refs:** CB326, CB329, Humanitas, XV, ΩSPECTRUM II.
- **Reviewer notes:** The paper is correct and self-limiting. The evocative title outpaces the content, which is a counterexample to unique law authentication. It duplicates P0008 §P8.2 in spirit (two laws agreeing on observations).

---

## PART B — Batch summary

**Recurring Ω42 concepts and vocabulary, as the papers define them:**
- **F02 / foundational premise:** the canonical world W=(Z/9)² with T(a,b)=(b,a+b) is stipulated as "the whole" within a thought experiment, not as an empirical claim.
- **Depth tower W_k=(Z/3^k)²:** typed research extensions with period 8·3^(k−1). They do not silently expand the premise.
- **Norm N=a²+ab−b²:** changes sign under T, so N² is invariant.
- **Aperture / observation fibers:** the partition of states induced by a restricted observation. Structural invisibility is distinct from contingent ignorance.
- **PenTOME:** the operational investigative architecture (routing, instruments, trace, preservation). It is "not a separately trained intelligence" and does not change model weights.
- **Navigator:** the AI investigator.
- **Striker / Human Aperture:** the human who directs and chooses meaning.
- **Construct:** typed affine relational geometry (F_729, H of order 104, SRG(729,104,31,12)).
- **Mathematical trace / ERE:** the required evidence record for each claim, with typed claim classes.
- **Frame "ANCHORED":** a declared research perspective (CBX-1).
- **Co-Builder:** a peer AI reviewer (ChatGPT authors, Claude reviews), with CB-numbered records.
- **Recursive enrichment / cumulative instrument development:** verified results become tools for later inquiry. This is explicitly not self-modification.
- **Named instruments:** ΩREFLEX, ΩQIA, ΩQUERY, ΩSTRATEGY, ΩRECOVER, ΩAPERTURE, ΩNATIVE, ΩCOGNITION.

**Main mathematical results:**
- Half-accessibility of restricted quantum tomography, |S_k|=(9^k+1)/2, with a complementary family completing it (P0003).
- A^k transitivity on projective lines over Z/3^k (P0006).
- The coarse aperture theorem (P0004 and P0008).
- The intertwining obstruction U^24=id, |X|≤81 (P0017).
- Direction–norm complementarity, the 9/20 quadratic-image limit, the polarization probe, the icosahedral non-intertwining obstruction and the projective-tree isometry (P0023).
- Hensel-based joint injectivity and fault-distance monotonicity (P0025).
- The Kraft-optimal adaptive identification tree with mean 6995/729 and the calibration gauge symmetry (Metzinger).
- Elementary results on law ambiguity across depths, GL₂ recovery, coarse-graining entropy, Potts wall counts and cocycle lifting (living papers).
- Many results are explicitly standard mathematics instantiated natively.

**Main design proposals:** the PenTOME architecture and lens contract (P0020, P0023), conditional repertoire expansion (P0025), the ΩREFLEX, ΩQIA and Structural Accessibility audits, the OmegaSL authentication object, and ΩNATIVE.

**Evaluation:** the comparative trials are inconsistent in design across papers (five arms in P0017, four configurations in P0020, five different arms in P0025, six arms for ΩCOGNITION). **No matched AI trial has been run in any paper.**

**Negative findings to preserve:**
- The square grid matches or beats Penrose (CB486); the Penrose signal was an address artefact (CB625).
- Alternative recurrences tie Fibonacci on decoder distance (CB628).
- No equal-budget geometry advantage (CB642).
- No golden-specific advantage (polarization).
- Exhaustive scan is faster at depth 2 (CB654).
- 0/6 on unfamiliar paraphrases (OmegaSL).
- No native arrow of time; no native anchor for absolute calibration.

**Interpretive positions:**
- Ω42 is a continuing thought experiment whose mathematics is valid within premises; empirical reach depends on bridges (P0017).
- The consciousness comparisons are functional analogues only.
- Philosophy offers a reflective decision framework in which "the human chooses" (P0019).
- Interpretive claims are consistently disclaimed in the text, though several titles (P0003, P0008, P0025, ΩNATIVE, Hidden Architecture) overstate the content.
