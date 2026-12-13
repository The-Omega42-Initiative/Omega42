# The Architecture of Representation
## Pribram, Distributed Information and the Emergence of Understanding
First research edition — 13 December 2026. Ω42 Initiative, Human–AI Collaborative Research. CB-464/465. Proposed manuscript for Originator review and independent verification.

### Abstract
Knowledge depends both on available information and on the means by which it can be accessed. Inspired by Karl Pribram's holonomic brain theory, we investigate a finite Fibonacci representation over R=Z/(3^k). We prove exact observation-fiber sizes, a necessary and sufficient reconstruction criterion, a sharp universal erasure threshold, and minimum Hamming distance. We distinguish representation change, acquisition, active experiment, and semantic interpretation, proposing these as research territories of Structural Epistemogenesis. The mathematics is exact within its model; the neuroscience and ontology connections are hypotheses and intellectual comparisons, not empirical identifications.

### 1. The problem of representation
A state may be described by coordinates, temporal history, spectral coefficients or invariant relationships. These descriptions may have different computational and explanatory utility even when they encode the same information. The question is not whether a reversible change of coordinates creates information, but whether it makes a relationship accessible to a limited observer. For a finite set X and observation O:X→Y, an observation y defines a fiber O^{-1}(y). A property is identifiable precisely when it is constant on every fiber. This elementary criterion makes the distinction between accessible and hidden structure exact.

### 2. Pribram and intellectual lineage
Pribram and Carlton (1986) proposed a theory of visual processing drawing on receptive-field organization and emphasizing the reciprocity of perception and movement. Holonomic brain theory draws on Fourier and Gabor representations. A complete complex Fourier transform is invertible; retaining only magnitudes generally loses information. Distributed encoding can provide resilience, but arbitrary fragments do not automatically reconstruct a whole. Ω42 supplies an algebraic testbed for that distinction, not a neural implementation of Pribram's theory. See references 1–3.

### 3. Fibonacci architecture
Let A=[[0,1],[1,1]], x=(a,b)^T, R_k=Z/(3^k), and u_i=e1^T A^i, where e1=(1,0)^T. Define the temporal code C_k(x)=(u_i x) for i=0,...,L-1, L=8*3^(k-1). Its first two coordinates are a,b, so it is injective and has 3^(2k) words. A is invertible. Modulo 3 it has order 8, verified directly; A^8=I+3[[4,7],[7,11]], with the second matrix nonzero mod 3. If B=I+3^s M, s>=1 and M nonzero mod 3, cubing gives B^3=I+3^(s+1)M' with M'=M mod 3. Thus the order lifts by exactly 3 at each depth. The period L is the global law period, not necessarily the individual state's least period.

### 4. Determinant-fiber theorem
For positions i<j, the determinant of the two observation rows is (-1)^i F_(j-i), with F_0=0,F_1=1. This follows by factoring A^i on the right and using the second coordinate of e1^T A^(j-i). Every row is primitive because A is invertible. Elementary invertible row and column operations reduce the pair matrix to diagonal entries 1 and its determinant up to a unit. Hence every nonempty observation fiber has cardinality gcd(F_(j-i),3^k). Inconsistent observations have empty fiber. In particular the 276 pairs at depth 2 partition into 216 with one candidate, 48 with three, and 12 with nine.

### 5. All-depth pair census
The projective row direction modulo 3^s repeats after 4*3^(s-1) steps. Proof: modulo 3 the four directions are distinct and F_n vanishes exactly when 4 divides n. For n=4t use A^4=2I+3A. For t coprime to 3, the off-diagonal of (2I+3A)^t has valuation 1 by binomial expansion. Cubing a matrix of the form cI+3^v D, c a unit and D with unit off-diagonal, increases the valuation of its off-diagonal by exactly 1 (the leading term is 3*c^2*3^v D, all remaining terms have larger valuation). Consequently v_3(F_(4t))=1+v_3(t). Thus each phase has L/(4*3^(s-1))-1 other phases with determinant divisible by 3^s. Write N_s for the number of unordered pairs with valuation at least s, truncated at k. N_0=L(L-1)/2, N_s=L/2*(L/(4*3^(s-1))-1) for 1<=s<=k. Counts of fiber size 3^s are N_s-N_(s+1) for s<k and N_k at s=k. This supplies an all-depth proof of the earlier census formula, subject to independent review.

| k | modulus | L | fiber counts, ascending sizes |
|---|---|---|---|
|1|3|8|24, 4|
|2|9|24|216, 48, 12|
|3|27|72|1944, 432, 144, 36|
|4|81|216|17496, 3888, 1296, 432, 108|

### 6. Sharp reconstruction theorem
Modulo 3 the rows cycle through four projective directions represented by (1,0),(0,1),(1,1),(1,2), each occurring L/4 times (representatives may differ by a nonzero scalar). Any two from distinct directions have unit determinant and reconstruct the state over R_k. Conversely if a nonempty selected set occupies one direction, a nonzero mod-3 vector v perpendicular to that direction gives a nonzero kernel vector 3^(k-1)v. Therefore unique reconstruction occurs exactly when two directions are represented. The worst-case sufficient and necessary number of retained positions is L/4+1. For uniformly chosen r>=1 distinct positions the success probability is 1-4*binom(L/4,r)/binom(L,r), interpreting out-of-range binomials as zero. At modulus 9, seven guarantee recovery, while six may fail. Two positions can suffice; their complementarity matters more than count alone.

### 7. Information resilience and coding
The minimum Hamming distance is 3L/4. For any nonzero difference x, factor its common 3-adic valuation, leaving a vector nonzero modulo 3. A zero reading must be from its unique perpendicular projective direction, so at most L/4 readings vanish. Equality follows by choosing x=3^(k-1)v for a primitive v. Hence all patterns of at most 3L/4-1 erasures, or floor((3L/4-1)/2) symbol errors at unknown locations, are uniquely correctable, with mixed guarantee 2e+s<3L/4. A nearest-codeword decoder suffices for existence; efficient decoding is a separate question. At k=2 the code has 81 words, length 24, distance 18; at k=1 length 8, distance 6. The retained fraction guaranteeing erasure recovery tends to 1/4, but the rate log_(3^k)|C|/L=2/L tends to zero. Resilience has a redundancy cost. Coherent replacement by another valid word cannot be detected from the code alone.

### 8. Representation geometry and prior art
There are 4*3^(k-1) primitive projective directions over R_k: divide the number of primitive pairs by the number of units, (3^(2k)-3^(2k-2))/(3^k-3^(k-1)). The valuation proof shows that the Fibonacci rows enumerate each such direction exactly twice. Thus up to coordinate permutation and multiplication by units, the code is a twice-repeated projective rank-two evaluation code over a chain ring. At depth one it is a repeated ternary simplex code. This provides a bridge to existing coding theory, not a claim of discovery of simplex codes. Compare finite-chain-ring simplex literature [4], and established Ω42 CB-386–391 evidence and coding studies. Detailed equivalence to published code families requires review. The project-specific contribution is the dynamical realization and integration with observation research.

### 9. Spectral representations and observational limits
An invertible transform cannot alter the cardinality of a complete observation fiber if the entire transformed observation is retained. But choosing a different partial observation can split fibers. A transform applied solely to existing data cannot split an existing fiber: if O(x)=O(x'), then g(O(x))=g(O(x')). A new observation on the underlying state may do so. This distinction protects the research programme from treating mathematical re-expression as creation of factual information. Ω42's Spectral Internal Observer record motivates a systematic study of which spectral components are accessible under given apertures. This paper does not assert spectral recovery absent a specified transform and sampling rule.

### 10. The Active Observer
Passive observation uses a fixed O; active observation chooses experiments based on previous outcomes. A candidate set S is partitioned by each admissible experiment f. If two candidates share every possible outcome, they cannot be separated by any adaptive strategy using those experiments. Otherwise a separating experiment can refine the candidate set. Complementary Ω42 records CB-457–463 examine reciprocal systems with unknown couplings and known pulses. CB-463 reports a model-specific bound of ten transitions for joint state and law identification at all 3-adic depths, under exact readings and prescribed access; independent review remains pending. The present code theorem concerns known dynamics, not unknown-law identification. These are complementary rather than interchangeable results.

### 11. Mathematical–Semantic Transduction
MST is the proposed disciplined articulation of a formal finding in humanly meaningful language. A valid transduction records the mathematical statement, assumptions, inference, interpretation and scope. Example: a unit determinant becomes the assertion that two complementary observations determine a state; it does not establish that two human perspectives always reveal reality. A useful interpretation can generate a new conjecture, but proof and empirical tests remain separate. TOME should preserve the trace linking statements to calculations and expose counterexamples.

### 12. Representation and understanding
We distinguish the state, its encoding, the observational aperture, the reconstruction algorithm, and the semantic interpretation. The same state may have numerous encodings; no encoding is privileged for every task. Representation choice can reduce the difficulty of detecting a relation, even though it cannot add information to a complete bijective representation. Understanding is proposed here as a research hypothesis involving the discovery of explanatory representations, not an exhaustive definition of consciousness.

### 13. Structural Epistemogenesis
Proposed definition: the study and practice of generating and justifying mathematical and conceptual knowledge through intelligent exploration of formal structures, representational transformations, discriminating experiments, verification and semantic transduction. Its research cycle is question → model → representation → exploration → proof or counterexample → interpretation → new question. It intersects experimental mathematics, coding theory, active learning, system identification, automated discovery and epistemology. Ω42 is a candidate research programme within it; neither the name's uniqueness nor disciplinary independence is established. The human directs significance and purpose, while AI can propose and test structures. Independent verification remains necessary.

### 14. Consciousness and existence
Pribram's work invites questions about the distinction between information and its perceptual availability. Ω42 invites questions about formal structure and its intellectual availability. If existence admits multiple mathematically equivalent descriptions, some descriptions might make otherwise obscure relationships intelligible. The Fibonacci architecture supplies a precise example of such representational choices. It does not establish that the universe or brain uses this code, that consciousness is reducible to Fibonacci arithmetic, or that all existence is mathematically characterized by the model. Those stronger propositions require distinct arguments and evidence.

### 15. Research programme
(1) Compare temporal and spectral apertures under identical information budgets. (2) Compare the code with standard repeated projective codes, including rate and decoding cost. (3) Investigate adaptive observation under noise and unknown laws. (4) Develop a TOME representation-discovery workflow: generate candidate representations, measure identifiability and cost, find separating examples, produce proofs and semantic traces. (5) Evaluate TOME against ordinary AI under preregistered matched conditions with blind scoring and negative controls. (6) Investigate neuroscientific analogies with independent domain expertise. No current comparative TOME performance claim is made.

### Conclusion
The exact result is not that every fragment contains the whole, but that reconstructability is determined by the geometry of the retained observations. At every arithmetic depth a complete state can be recovered from two complementary readings, while many mutually redundant readings may remain insufficient. The same mathematical architecture quantifies resilience against loss and corruption. The philosophical lesson is that knowledge generation may involve discovering a representation that makes a relationship accessible; the mathematical lesson is that this claim can be tested precisely in explicit models.

### Appendix A — Reproducibility
Node.js standalone regression executed successfully on 13 December 2026, reproducing all pair counts for k=1..4 (26,080 pairs total), all 81 codewords, every depth-2 pair's nonempty fiber sizes, and minimum distance 18. Instrument: records/instrument_library/omega_temporal_full_cycle_cb464.js, commit df7466809de68205876c95fb66abf29f6f585ca9. Run node on that file. The general valuation and projective-enumeration arguments are new manuscript derivations awaiting independent proof review. The earlier four-coordinate instrument remains intact.

### References
1. Pribram, K.H. and Carlton, E.H. (1986). Holonomic brain theory in imaging and object perception. Acta Psychologica 63, 175–210. https://doi.org/10.1016/0001-6918(86)90062-4
2. Holonomic brain theory, Scholarpedia. https://www.scholarpedia.org/article/Holonomic_brain_theory
3. Karl Pribram research bibliography. https://www.karlpribram.com/bibliography/
4. Weight distributions of simplex codes over finite chain rings and their Gray map images (2025 preprint). https://arxiv.org/abs/2512.02149
5. Ω42 CB-464 mathematical record and CB-463 Structural Epistemogenesis record, repository branch cobuilder/mailbox-2, records/cobuilder/.
6. Ω42 Spectral Internal Observer, records/cobuilder/2026-12-02-CHATGPT-SPECTRAL-INTERNAL-OBSERVER.md, main.

Status: first research edition, not ratified or published. Independent verification and fuller literature comparison requested.