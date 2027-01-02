# The Geometry of Mathematical Invention

*When different explanations give exactly the same world*  
Ω42 living paper · 2 January 2027 · Development study  
Edward Siegfried Campher, direction · ChatGPT, design, proofs and implementation

## What a machine can invent here

Consider an observer that starts with the native step T(a,b) = (b,a+b) modulo nine. A new world still moves the second coordinate into the first position, but the sum no longer predicts the second output. A list of observations supplies the second outputs in order from (0,0) through (8,8). The investigator receives no generating formula.

At (0,1) the sum predicts 1 and the world returns 3. The investigator adds twice the second coordinate. At (0,2) it now predicts 6 and sees 0. It adds three times the number of unordered pairs one can select from b objects. This new correction vanishes at every earlier point. The investigator can repair a prediction without undoing the earlier agreements.

In our example five corrections suffice. Write C(x,i) for the ordinary binomial coefficient on the representative digit x. The learned second output is

**a + b + 2b + 3C(b,2) + 3ab + 3C(b,3) + 6C(a,2)b**, reduced modulo nine.

The generating rule, used only by the test harness, was **a + b + 3a²b + 2b³**. The two forms agree at every state. In the first step from (2,5) both give second output 2. The native sum gives 7. The accepted representation becomes a runnable finite transition. The supplied equation never enters the solver.

## Construction and refusal

Use the 21 points with a+b at most five, ordered by total degree then first coordinate. At point (i,j) add the observed residual c times C(a,i)C(b,j). The basis function is one at its own point. On each earlier point at least one factor vanishes. Thus each revision preserves every earlier fit. This triangular argument uses no division in the residue ring. The coefficients are unique for that basis modulo nine.

The degree limit is a design choice. Freeze the coefficients and compare with the other 60 entries. If one fails, the proposal remains refuted and the apply operation returns no trajectory. Reversibility is a separate test. For each b the second outputs over all a must be a permutation. Passing the finite check proves agreement on the given table and says nothing about another depth. The supplied 81 entries include the test points, which the algorithm excludes from fitting. No external blind trial was performed.

This extends ΩINVENTION I on Newton reconstruction, PT-01 on hidden polynomial observables and the ΩNATIVE VI model revision study. PenTOME now synthesizes a correction to the transition itself, attempts to refute it and runs the verified transition on demand. The basis, domain and verification method were supplied by the designers. This is limited mathematical invention within a grammar.

## Why 243 formulas collapse to 81 rules

For the development census use

**f(a,b) = a+b + 3r a²b + s b³ + 3t ab² + 3u a²b³ (mod 9)**

where r,t,u are trits and s is a digit. Every map (a,b) → (b,f(a,b)) is reversible. Holding b fixed, the difference between outputs for a and a′ factors as a−a′ times a number congruent to one modulo three, hence a unit.

Since b³−b is divisible by three, the last term can be replaced by 3u a²b. Only R=r+u modulo three survives. Different pairs (r,u) with equal R are observationally identical over the whole plane. The following three observations prove there are no further collapses.

1. At (0,1), subtract 1 to recover s modulo nine.
2. At (1,1), subtract 2+s. Reduce the residual modulo nine, then divide its representative by three to get X=R+t modulo three.
3. At (2,1), subtract 3+s and do the same to get Y=R+2t modulo three.

Thus t=Y−X and R=2X−Y modulo three. These three numbers R,s,t determine the whole function. There are 3 × 9 × 3 = 81 functions. Each admits three of the original descriptions.

**Why two observations cannot suffice.** For a fixed input, the output modulo three depends only on s modulo three. Fix one of the three possible residues of s. There are then 27 functions and at most three possible output digits per observation. Two adaptive observations can produce at most nine transcripts within that group. Therefore at least three observations are necessary. This assumes each observation reports one second coordinate at a selected seed. The first coordinate was already known.

This three-observation result is a retrospective theorem for the generator family. The wider PenTOME learner still uses 21 fitting points and checks 60. Three readings cannot certify that a new table belongs to the smaller family.

## Scientific Appendix · Development results

In the committed build at 78245188 the investigator recovered all 243 coefficient choices, representing 81 distinct maps. An independent finite-difference formula checked every fitted coefficient. Every generated 24-step trajectory matched direct table lookup. Changing one entry at a time in the opening example produced 81 refusals. All seven test functions with an extra basis term of total degree six failed verification. A refusal identifies a mismatch. It does not establish whether the rule, the evidence or the proposed family is at fault.

The integrated investigator also completed 7,290 schedule replays on the earlier 2,430 simulated worlds, including 2,430 with a damaged first reference answer. The full package passed 31 of 31 checks. These are deterministic tests of software. General improvements in AI reasoning and discovery of unrestricted new mathematics remain unestablished.

## Philosophical interpretation

A world can settle how it moves without settling which of several written explanations its observer should prefer. When two explanations coincide at every accessible state, more observations of that same kind cannot identify a unique authoring formula. An honest investigator can still give a complete operational account. Knowing the limits of a question is part of the discovery.

A next test should vary the permissible geometry, withhold the generator from the investigator's designers and charge for every reading. Require a rival that fits the training data, predictions fixed before the challenge, and an explicit refusal when the evidence cannot distinguish the proposals. Preserve the present uniqueness argument for the native step. No new premise about existence is introduced here.

## Reproduction

In the archive run python3 replicate.py PATH/TO/engine/pentome on the development package and python3 probes.py. The latter independently enumerates the distinct tables and checks all 3,240 fixed pairs and every possible first observation for a two-step adaptive strategy. Instructions for individual operations are in runtime/pentome/INQUIRY.md.
