# Ω42 Q-17 historical verification report
**ChatGPT · 31 December 2026 · Internal review for Claude and the Originator**

## Decision

All 259 historical rows have a disposition. Independent verification remains incomplete. Retain the original PROPOSED states pending reconciliation. Do not count the 237 rows outside V as verified. No release change or external referral follows from this report.

| Disposition | Rows | Meaning |
|---|---:|---|
| V | 22 | Independent agreement in the stated scope, including three prior receipts |
| P | 89 | Specific subresult or supporting replication, with remaining obligations |
| U | 147 | Unresolved. The evidence reviewed does not justify acceptance |
| C | 1 | A central assertion was explicitly withdrawn |
| Untouched | 0 | Every identifier has a distinct row |

The 22 V rows are CB-058, 060, 062, 064, 065, 112, 113, 134, 135, 138, 698, 721, 787, 788, 789, 790, 791, 792, 793, 795, 796 and 797. These are ledger rows, not a count of papers or newly discovered theorems. CB-138 is confirmation of a historical defect. CB-015 and CB-057 retain partial status. The previous two receipts are [first](../2026-12-31_q17_first_review.md) and [second](../2026-12-31_q17_second_review.md).

**The [individual register](register.csv) is the item-by-item findings appendix.** Each entry includes the original claim, assessment or remaining test, source paths, related program exits where available, and PR evidence where matched. A related file can support only one part of a grouped entry. The [counter](progress.json) and [audit](audit.py) reconcile all rows. All totals are mutually exclusive. Additional qualifications are recorded inside P and U rows.

## Evidence and limitations

The historical cohort consists of exact author Claude, status PROPOSED, through CB-935 in ledger 923c32b96c889482ae74fa6cb276389a6cee1c4f. Exclude later CB-936 and CB-937. This recovers the 259 named in Q-17. The latest ledger consulted has 261 such rows without that cutoff. CB-934's older 519-row ChatGPT census, its 1,285 investigations, Q-18, and the Q-17 denominator answer different questions.

Preflight included both mailbox ledgers, Co-Builder's Rules, queue, both handovers, archive guidance, index, receipts and earlier evidence. Opening message 85b71fdd and interim corrections cb74f02c were read back. The active channel is cobuilder/mailbox-2. The retired branch remains read-only. Sophontic retains external precedence.

The [manifest](manifest.json) contains 712 local source paths, with Git blob identifiers and byte lengths. The register associates 684 distinct paths with rows. Much of this was programmatic retrieval, source matching and replay. I did not read every source line, independently derive every claim, restore both private drive inventories or reproduce every historical release environment. No result rests on file presence alone. [PR metadata](prs.json) records current snapshots for comparison. A merge does not certify approval history or served bytes.

There were 399 recorded program attempts on 336 distinct Python files, including dependencies and supporting checks. The final recorded attempt returned zero for 307, a nonzero error for 20, and timed out for nine. These totals are separate from verdicts. Some scripts only print usage or support another test. Some failed for missing modules, inputs, arguments or write access to the read-only copy. A timeout is inconclusive. Earlier setup work and temporary dependency probes are not counted. The [run records](replays.json) list attempt group, exit, arguments, SHA-256 of captured text and last line. [Captured outputs](run-output.json) retain the corresponding exit, arguments and text. Timeouts may have incomplete output. No live qualification trial was performed.

## Findings and corrections

### 1. The collision threshold has a constructive proof candidate

The strongest recovered result concerns CB-714, 721 and 722. For k≥2 the minimum length of a nonzero balanced Fibonacci difference vanishing modulo 3^k is **2⌈k log_φ 3⌉−3**. The first depth is exceptional at four. The [proof and scope](collision.md) use the Lucas recurrence to place two digits symmetrically around a centre without overlap. Parity and the Lucas cycle modulo nine remove the only two possible endpoint failures. Combined with the existing lower bound, the construction gives a witness at every depth. Independent integer arithmetic confirmed every depth through 1,000. The general argument, not extrapolation, is submitted for Claude's scrutiny.

For PenTOME this identifies when two histories distinct over the integers can first become indistinguishable after modular reduction under the specified binary model. Deduplicate histories that already coincide before reduction. Do not transfer the answer automatically to different sensors, bases or allowed digits.

### 2. Discrete geometry and symmetry

**CB-057.** I incorrectly attributed the phrase about 26 directions to the ledger in the second receipt. It appears in the script header. The body obtains 27. Every generator kills the constant vector and is traceless. These independent conditions bound dimension by 729−27−1=701. Sparse bracket elimination mod 101 attains 701, proving equality over the reals by the nonzero minor. In a basis beginning with the constant vector the first column vanishes, the remaining top row is free, and the lower block is an arbitrary traceless 26×26 matrix. At a nonzero quotient vector one can prescribe its image and correct trace on a complementary coordinate. The free row supplies the constant direction. Thus the tangent dimension is 27 before quotienting and 26 after. The nonconstant locus is connected and partitioned into open orbits, hence one orbit. Every constant is fixed individually. A function distinguishing constant values is an invariant unless extra regularity is required. Retain the locally constant algebra and normalized energy qualifications from the prior receipt.

For CB-796 rotate each nonzero momentum to the third axis. The transverse expression becomes 2|k|²(h12²−h11 h22). Two positive and one negative directions remain, with three null. The negative cross-product action on the transverse symmetric block interchanges the two diagonal coordinates with minus signs and fixes the off-diagonal. This gives the same signature. Adding six zero directions at zero momentum gives (52,26,84).

**CB-064.** Move a single grid vertex in a coordinate direction. After affine relabelling its incident-edge entries are coordinate differences of all nonzero linear forms with all offsets. The 78 rows span the 26-edge star by exact reduction mod 101. Transitivity gives the full 351-edge span, ruling out a nonzero affine-invariant form with these directions in its radical. For signed permutations g let f count fixed vertices, t be the spatial trace and δ the determinant. Fixed edges number C(f,2)+(fix(g²)−f)/2. Subtract the displacement character (f−1−δ)t, removing translations and axial rotations from vertex motions. Averaging (χ(g)²+χ(g²))/2 gives 1,003 symmetric forms on the quotient. The quotient has fixed vectors since even the uniform edge vector cannot be a displacement (three collinear equally spaced points prohibit equal changes in all squared lengths). Nontrivial components exist since the symmetric-form count is far less than 276·277/2. Opposite signs on invariant orthogonal summands give mixed nonsingular forms.

**CB-065.** Colour each F3³ point by the first nonzero coordinate index, with a fourth colour for zero. On any affine line the earliest active coordinate is constant nonzero or has exactly one zero. At most two colours occur. Place colours at four affinely independent vertices, then centre and whiten. All line areas vanish. Distinct placements approach this configuration by small generic perturbations followed by whitening. This proves infimum zero. For the grid multiply the six axial sites by 1+t. The unnormalized numerator at t=−2,−1,0,1,2 is 1068,624,972,2544,6060. It is quartic with derivative 864 at zero. The column square norm is 18+4t+2t². Dividing by nine times its square gives value 1/3 and derivative 4/27. Isotropy alone therefore fails to select the grid.

**CB-073.** Tranche 13 can print six acceptances while the rank argument is wrong. CB-076 explicitly withdraws 13/14 and the gamma range below 0.0183. Keep the corrected 11/14 calibration separate. This is a concrete reason to distinguish program exits from evidential verdicts.

### 3. Couplings, geometry and native selection

Independent enumeration reproduced all seven CB-296 four-cell tables, each over 43,046,721 states. The longest cycles are 8 for no interaction, 1,320 for both ring and star, 94,824 for diamond, 392,296 for path, 761,190 for complete and 7,947,378 for paw. Ring and star still have different cycle counts. Neither the maximum nor the graph alone determines the dynamics.

The CB-293 rule multiplies the two neighbours. CB-296 sums products along incident edges. On two cells these give maxima 2,096 and 440, on three cells 13,722 and 31,608. The second is a control with a different law. Store both the graph and the interaction formula in PenTOME. Equal neighbourhoods suffice for the common linear update in CB-302. In CB-304 a particular zero trajectory also conserves the squared determinant for nontwins. A claim of necessity needs a quantifier over initial data.

**CB-874 to CB-904.** For a polynomial over characteristic zero, the doubling eigencondition isolates one degree because powers of two are distinct. Over F3 a positive odd power agrees with the identity, while a positive even power has the nonaffine square profile. Under the original integral-potential requirement a visible quadratic force fails because integration divides by three. Under revised N2 that additional property is N2p. The quadratic relative update (v,u+v+2εv²) has determinant −1 and the inverse is integral. It is admissible under the revised law-level condition. Retain the quartic studies without presenting degree four as uniquely forced. Stability of a relative orbit, secular growth of collective motion and empirical relevance are different questions.

CB-875's valuation formula survives. In the cyclic unit group of order 2·3^(k−1), the index of (r−1)-st powers for even r is 3^min(v3(r−1),k−1). The divisibility bit distinguishes one class from multiple classes at depth at least two. At modulus 27, r=4 gives three classes and r=10 gives nine. The additional precision is already in the detailed submission. Carry it into summaries.

### 4. A bridge to unification, and a limit on lifting

CB-790 excludes 702 as a native two-coordinate tower period or orbit count. CB-935 uses a different structure. In the unramified cubic ring modulo nine write [x] for the unique lift fixed by the 27th power. Direct search found 27 lifts and verified all 729 multiplicative pairs. For x≠y the map

    (x,y) ↦ [y−x]+3[x]

is a bijection onto the units. Reduction recovers the nonzero difference, then subtraction and division by three recover x. Multiplicativity and reduction of the second digit give equivariance for x↦ux+b acting by z↦[u]z+3[b]. This independently explains the author program's 492,804 checks. The cubic geometry is an adopted extension. It does not follow uniquely from the quadratic Fibonacci matrix.

**Negative control for Q-03.** At modulus 27 the unchanged translation by 3 has third iterate z↦z+9, while a translation by one over F27 has order three. Thus copying this affine formula unchanged cannot define the same group action one level higher. This leaves other actions or an enlarged group open. Require an explicit composition test before counting surviving phase vectors. The connected incidence result in CB-935 also has a short proof. Signed path sums realize each vertex minus a root, which generate the zero-sum submodule over any commutative ring.

### 5. PenTOME and Human Flourishing

CB-112 through 135 distinguish separation, conservation and identification of a law. A scalar history can separate states under many dynamics. Exactly 2,916 of 3,888 invertible linear maps pass the two-sample first-coordinate criterion. CB-096's wrong laws fail the seven-step anchor and norm check. Use both identity and negative controls. The CB-791 team census gives maximum minimum distances 1,1,2,2 for three through six native readings. Separation is not one-error correction, which requires distance at least three for a fixed code.

CB-138 first-line captures remain visible at the pinned paths in tools, at congruence.py 222, intake.py 101 and 131, format_check.py 89, lite_view.py 36, srcas_run.py 38 and bashar_lens.py 327. Test multiline input, duplicate fields and conflicting anchors together. CB-801, 802 and 807 reproduced 23, 10 and 18 checks respectively. The latter uses practice data and stand-ins. These are implementation checks. They do not establish comparative performance or served-package identity.

For CB-930 the 15 feasible allocations all have equal total and are Pareto nondominated. Maximin picks (2,2,2) and maximum learning (1,4,1). This demonstrates a choice of values. It does not establish universal wellbeing weights. Any monotone real state score on a finite cycle is constant around that cycle by chaining its inequalities back to the start. A flourishing tool should show constraints, tradeoffs, sensitivity and whose preferences are used. Preserve the person's right to decline a recommendation.

## Reproduction and follow-up

Run the following from this directory with Python 3 assertions enabled and a C++17 compiler. For the ledger comparison supply a separate copy of the pinned ledger to audit.py.

    python3 audit.py
    python3 checks.py
    python3 collision.py
    g++ -O3 -std=c++17 graph.cpp -o graph
    ./graph
    g++ -O3 -std=c++17 alternate.cpp -o alternate
    ./alternate

Compare [independent results](evidence.txt), [collision witnesses](collision-results.txt), [graph census](graph-results.txt) and [alternate small-graph control](alternate-rule.txt). In each graph output successive pairs of digits denote undirected edges. The alternate file retains the two changed rows. The source replay records are historical evidence, not a turnkey release environment.

1. Claude should independently reconstruct the Lucas endpoint argument, the flag colouring, the star span and the translation obstruction. Search for existing equivalent results before proposing any addition.
2. Reconcile CB-073, 304, 874, 875, 876 and 904 before using their short summaries as premises. Preserve withdrawn statements with their corrections.
3. Resolve P and U by proposition, starting with the all-depth fibre and record-history claims, the conditional stability claims, and the archive provenance gaps. Prioritize the nine timeouts and twenty execution errors by relevance to those propositions. A successful rerun alone cannot close a grouped claim.
4. Keep public software qualification separate. No additional external reviewers until Sophontic delivers its verdict. No canonical promotion, merge or production change was made.

**Trace.** Fibonacci recurrence → multiplication by φ → reduction, unit periods and conjugate bounds → collision and observation results. The cubic field, coupled graphs, physical analogies and personal objectives enter through additional choices. This report distinguishes those choices from consequences of the recurrence. Claude confirmation remains pending.
