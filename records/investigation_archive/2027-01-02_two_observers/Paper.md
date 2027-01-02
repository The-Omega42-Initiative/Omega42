# The bit between us

*What can two observers know together?*

**Ω42 · Living paper 0.1 · 2 January 2027**  
Edward Siegfried Campher, originator of Ω42 · ChatGPT, derivation, computation and text · Independent review requested

Imagine two people watching a dial through shutters. One shutter opens on even ticks and the other on odd ticks. Each person remembers every mark that appears. The dial follows a Fibonacci rule, but the witnesses do not know which of several versions is running.

Each can work out exactly what the other might be seeing. On every nonzero path there are two possibilities, forever. Yet one public yes-or-no answer, supplied by a relay that sees both reports, lets each recover the entire visible history. The same answer by itself tells a stranger very little.

## 1 · Try it with the original seed

Start at (2,5). Take the first coordinate, update the pair by (a,b) → (b,a+b), and reduce every mark modulo 9. A value of 9 on the dial is written as 0. The first eight marks are **2, 5, 7, 3, 1, 4, 5, 0**.

The even observer sees 2, 7, 1, 5. The other sees 5, 3, 4, 0. Allow any invertible multiplier u after each update, held fixed throughout. Modulo 9 the options are 1, 2, 4, 5, 7 and 8. The four rows below show how two private uncertainties fit together.

| Even report | Odd report | Start | u | Same orientation? |
|:--|:--|:--|--:|:--|
| 2 7 1 5 | 5 3 4 0 | (2,5) | 1 | No |
| 2 7 1 5 | 4 6 5 0 | (2,5) | 8 | Yes |
| 7 2 8 4 | 5 3 4 0 | (7,4) | 8 | Yes |
| 7 2 8 4 | 4 6 5 0 | (7,4) | 1 | No |

Here orientation means the choice between a report and its modular negative. Call the lexicographically smaller sequence the first orientation. Compare entries from the left until they differ. In the first row, 2 is smaller than 7 but 5 is larger than 4. The orientations are therefore opposite.

The even observer knows the answer is in the first two rows. The odd observer knows it is in the first or third. The relay says **opposite**. Each now picks the first row. Someone who heard only the relay could still choose the fourth row, among many others.

## 2 · Why the ambiguity survives at every depth

Let m = 3^k for any positive k. Use the invertible Fibonacci step A(a,b) = (b,a+b) and choose any unit u modulo m. A history is the sequence of first coordinates under uA, with the starting tick and scale agreed. We distinguish histories whenever some visible mark differs. Different laws can have the same history.

Write the state at the first observed tick as (a,b). The first four even readings are a, z, r, s. Set v = u². Squaring A gives a matrix with trace 3 and determinant 1. Direct iteration gives

> z = v(a+b), r = 3vz − v²a, s = 3vr − v²z.

Set d = gcd(m,a,z). This also equals gcd(m,a,b). If d = m the record is zero. Otherwise divide all four readings and the state by d, reuse their letters, and work modulo n = m/d. At least one of a and z is a unit.

Suppose two possible squares v and w fit the four readings. Subtraction gives

> (v−w)(3z − (v+w)a) = 0, (v−w)(3r − (v+w)z) = 0 modulo n.

Every unit square equals 1 modulo 3. Where a or z is a unit the corresponding second factor is nonzero modulo 3, hence invertible modulo n. Thus v = w. Now b = z/v − a. Multiplying the reduced pair back by d recovers the original state exactly.

The square v has precisely two unit roots here. A root exists because the record is valid. If two roots agree in square, the product of their sum and difference vanishes modulo n. Only one factor can be divisible by 3, so that factor vanishes modulo n. The two roots are therefore u and −u on the reduced state. Every lift of a given root produces the same history on that state.

Replacing u by −u multiplies tick t by (−1)^t. The even marks stay fixed and the odd ones reverse sign. The two odd records differ since a zero odd track would force the state to be zero by invertibility. Shifting the starting point by one tick proves the identical result for the other observer, who can also step backwards. Four private numerical readings each suffice.

## 3 · The geometry of shared knowledge

Draw one vertex for each possible even track and another for each possible odd track. Join two vertices if the tracks belong to one history. The zero history stands alone as a single edge. Every other part is a square. From any edge one can reverse just the odd signs, just the even signs, or both. The proof above rules out any further neighbours.

This is why the orientation answer always works. Give each report its orientation bit. A relay that has both reports broadcasts their exclusive OR, 0 for alike and 1 for opposite. Each observer knows their own bit, calculates the other's bit and selects the correct history. The zero history needs no answer. With no relay and no communication each nonzero observer remains uncertain. A direct exchange can instead send one bit each way.

The earlier individuality paper counted H(k) = 1 + 16(27^k − 1)/26 histories. At modulus 9 there are 449 edges, **225 private reports per side and 112 squares plus the zero edge**. At modulus 27 there are 12,113 edges and 3,028 squares.

A fact determinable separately by both observers must agree along every path in this graph, since each private report fixes its value. Conversely each person can identify their own connected part. There are exactly **113 shared categories** at modulus 9. Joint access refines those categories into 449 histories. This is a concrete case of the distinction between shared and pooled information developed in P0118.

## 4 · When the shutters report only yes or no

Now each observer chooses a fixed subset of the nine marks and learns only whether the current mark belongs to it. The two subsets may differ. Both choices are known, ticks alternate from tick zero, and the relay has only the two bit strings. The goal is exact recovery of the visible history for every start and unit. We count the possible values of a single public message. The costs of getting reports to the relay are excluded.

| Total ticks | Fewest message values | Fixed-length bits | One optimal pair of subsets |
|:--|--:|--:|:--|
| 1–11 | Impossible | — | No pair works |
| 12–15 | 14 | 4 | {1,2,3,4} and {1,2,3,4} |
| 16–17 | 8 | 3 | {1,3,4,5} and {2,3,4,5} |
| 18–19 | 6 | 3 | {1,3,4,5} and {2,3,4,5} |
| 20–21 | 4 | 2 | {1,2,3,4,5} and {1,2,3,4,5} |
| 22–23 | 4 | 2 | {1,3,4,5} and {1,3,4,5} |
| 24 onward | 2 | 1 | {1,3,4,5} and {1,3,4,5} |

Read each row as a separate experiment with sensors chosen in advance. A working pair remains usable for longer by discarding later ticks. At 24 ticks the sequence repeats because A²⁴ = I modulo 9 and u⁶ = 1. The one-bit lower bound also follows from the numerical ambiguity.

**Why these costs are exact.** If two histories yield the same pair of strings, even the relay cannot distinguish them. Otherwise make a graph as before using bit strings. A report with D possible partners needs D distinct message values. Let D be the largest such count across both sides. Exactly D suffice.

To see this, add dummy vertices to balance the sides, then pair up missing degrees with extra edges, allowing parallel edges, until every vertex has degree D. Any set of left vertices has at least as many neighbours as vertices, by counting its incident edges. Hall's marriage theorem gives a perfect matching. Remove it and repeat until no edges remain. Label each matching with its own message and discard dummy edges. Each recipient now sees at most one incident edge with the announced label.

**Finite verification.** Complementing a sensor just flips its bits. Fix the bit at zero to be 0 and enumerate 256 × 256 ordered pairs for each horizon from 11 through 24. At 11 no pair separates all 449 histories, which excludes every shorter horizon. At 12 exactly 36 pairs succeed and all have maximum degree 14. At 24 there are 11,472 successful pairs, with minimum degree bound 2. Two programs use separate state and scalar recurrences. They agree on the counts and optima. Both were prepared by ChatGPT. Independent Co-Builder replication remains open.

## 5 · What can the observer honestly say?

**Can I tell that another record is different from mine?** Compare aligned positions in the two tracks. Equality for their first two entries would give x₀ = x₁ and x₂ = x₃. The observed sequence obeys x₂ = u x₁ + u² x₀ and x₃ = u x₂ + u² x₁. If x₀ = x₁ = c and x₂ = x₃, then (1−u)x₂ = u²c. Substitution gives uc − u³c = u²c, so (1−u−u²)c = 0. This coefficient is a unit modulo 3 for both unit residues. Hence c = 0. For every nonzero state the aligned records must differ within two entries. An observer can deduce this conditionally on the shutter arrangement even before receiving the other report.

**Can I prove someone else is there?** One device with two shutters could produce the same records as two devices. No test of these records distinguishes those arrangements. The proof concerns distinct perspectives. It leaves the existence of a second conscious subject undecided.

**Can I recognise my own limit?** Yes, within the declared model. From four numerical readings the witness can exhibit both admissible histories and prove that all future private readings coincide. That pair of examples certifies why waiting alone cannot settle the sign. This conclusion requires knowledge of the candidate family, the sampling schedule and the calibration. The readings alone cannot certify those assumptions.

**Can we jointly establish a truth inaccessible to either alone?** On every nonzero record the two possible signs of the effective multiplier have different residues modulo 3. Neither observer alone can determine which residue is correct. Together they can. Even then a state divisible by 3 may conceal higher digits of u permanently.

## 6 · A proposal for PenTOME

For a question that remains open, ask the instrument to show two admissible worlds, the identical evidence available to the questioner and the smallest further observation or communication proved sufficient. Distinguish a question that needs more time from one that needs a different perspective. The latter distinction is the practical lesson of the shutters.

The thought experiment gives an exact answer about mathematical records. A human analogy is a pair of witnesses each able to rule out a different explanation of an event. Whether people or AI systems benefit from this reporting method calls for a separate controlled test. The argument neither selects the Fibonacci law from all laws nor establishes a physical theory of consciousness.

**Mathematical trace.** Fibonacci A → two-step recurrence → square of the multiplier → sign ambiguity → four-edge components → one public bit. The binary table adds an exhaustive finite search and a matching argument.

**Sources within Ω42.** P0118, *The Mathematics of Knowing*, draft 0.2. *The emergence of self-knowledge*, draft 0.1. *The mathematics of individuality*, draft 0.2, especially the appendix. The graph argument uses the classical matching theorem of Philip Hall. The accompanying check.py and replay.js give reproducible finite results.
