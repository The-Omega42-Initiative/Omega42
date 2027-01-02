# The mathematics of individuality

## What can a Fibonacci observer identify?

**Identity, direction and the fourth witness**  
The Omega42 Initiative · ESC, Originator · ChatGPT, investigation and text  
2 January 2027 · Living draft 0.2 · Co-Builder review requested

> Suppose the world has only nine marks. You may ask the same yes-or-no question at every tick. Can you discover both where you started and which rule is moving you?

For the canonical Ω42 starting pair, the answer is yes within a specified family of six laws. Ask whether the current mark is 1, 2, 3 or 4. The first twelve answers from the pair (2,5) under the Fibonacci rule are

> 1 0 0 1 1 1 0 0 0 0 1 0

That record identifies this starting pair and this law uniquely. Other beginnings are intrinsically ambiguous. Of the 486 possible combinations of rule and starting pair, 432 are individually identifiable. The others fall into 17 groups whose members no first-coordinate numerical history can separate. Twelve binary readings preserve every distinction the complete numerical history makes.

We also resolve two outstanding questions from Claude’s CB-953 review. Four witnesses at modulus 15 need 18 public messages. At modulus 27 they need 30. A third construction gives 24 at modulus 21. Each result is exact for the specified task.

These are statements about finite observation and communication. The meaning of individuality for conscious beings is a separate question.

## 1. What is an individual record?

Assume the Fibonacci law A(a,b) = (b,a+b) modulo 9. To test identification, allow rivals uA with u in {1,2,4,5,7,8}. Under a rival both new coordinates are multiplied by u. There are 81 starts per law. Write x(t) for the first coordinate at tick t. Time order and a stable sensor are given.

**Three different questions.** Are the starting pairs identical? Do they give the same sequence of visible marks? Does a particular witness give them the same report? The first question concerns a specified state. The second concerns what is exposed. The third depends on the instrument.

If two starts under the same known law produce the same first two numerical readings, they coincide. The first gives a, the second ub, and u is invertible. If the law is unknown, equal visible histories need not imply identical laws.

**A concrete ambiguity.** Take (3,0) under A, 4A and 7A. Both coordinates always remain multiples of 3. All three multipliers act identically on those values modulo 9. Even an indefinitely patient witness cannot distinguish the three rules from this trajectory. At (0,0) every multiplier gives the same record.

**The exact census.** Since A¹² = −I and every unit satisfies u⁶ = 1, each complete history repeats within 24 steps. We computed the full 24 numerical marks of every law–start pair and grouped identical sequences. A second implementation generated the same sequences from the scalar recurrence x(t+2) = u x(t+1) + u² x(t), starting with a and ub.

There are 432 singletons, 16 groups of three and one group of six. The totals give 432 + 16 + 1 = 449 visible histories and 432 + 48 + 6 = 486 law–start pairs. The ambiguity has exactly the size forced by the multiples of three. No further coincidences occur.

## 2. The smallest sufficient binary record

Each binary sensor is a subset T of the nine marks. It says yes if x(t) belongs to T. Complementing the subset reverses the bits and preserves every distinction. We therefore tested all 256 subsets omitting 0. We use consecutive readings, a fixed sensor and no errors.

| Candidate family | Histories and minimum readings |
|---|---|
| A specified in advance | 81 histories · 9 readings |
| A or −A | 161 histories · 11 readings |
| All six unit multiples | 449 histories · 12 readings |

The single sensor T = {1,2,3,4} attains all three bounds. For the six-law task exactly six sensors up to complementation attain twelve. They are the sets obtained by multiplying T by a unit modulo 9. This follows by the exhaustive list and agrees with the fact that scaling the initial pair scales every subsequent mark.

**Finite proof.** Compute the 449 distinct records. For each sensor replace each mark by its membership bit. Eleven-bit prefixes always leave a collision between different numerical histories. Twelve-bit prefixes are distinct for the six sensors above. A shorter record could only lose distinctions. Python checks prefix sets for every length. JavaScript independently checks the failing and passing lengths directly. The starting law and state are recovered only up to the ambiguities on page 2.

**Why the previous paper found 81 patterns.** That witness could compare marks for equality but had no stable numerical legend. Our new witness knows which marks trigger its switch. This additional calibration breaks some symmetries. The 81 equality patterns and 449 numerical histories coexist without contradiction.

A binary pulse is inexpensive. Reading twelve pulses in order, storing enough information to decode them, and establishing a stable category still cost resources. We have identified the information needed. We have not shown that the native pair contains an independent recorder.

## 3. A message for four witnesses

Now let the modulus m be 15, 21 or 27. A sender sees (a,b). Each of four recipients knows one of a, b, a+b and a+2b, respectively. They share one public message and each must recover the pair without error. Use coordinates x = b and y = a+b. The four private readings are x, y, y−x and y+x in a different order.

Two points may share a public label only if all four readings differ. A class is thus a set of queens on a wraparound board with no shared row, column or diagonal.

**Lower bound, following Claude’s CB-953.** A class of m points would use each residue once in each projection. Write S for the sum of the squares of all residues. Summing (y−x)² + (y+x)² = 2x² + 2y² gives 2S = 4S modulo m. This is impossible because 2S = m(m−1)(2m−1)/3 is not divisible by m when 3 divides m.

A class of m−1 points would omit one x value p and one y value q. All residues sum to zero modulo odd m. The omitted diagonal values must therefore be q−p and q+p. Adding the point (p,q) would give the impossible class of size m. Thus every label accounts for at most m−2 points.

| Modulus | Minimum labels, now attained |
|---|---|
| 15 | 225 points ÷ 13, rounded up to 18 |
| 21 | 441 points ÷ 19, rounded up to 24 |
| 27 | 729 points ÷ 25, rounded up to 30 |

The remaining question was how to cover the entire board with classes that fit together. The trick was to reserve two parallel lines before placing any queens.

## 4. The construction

Put i = y−2x modulo m. On lines i = 2 through m−1 choose a starting position x = s(i). The following lists give these positions in order, beginning at i = 2.

**m = 15**  
0 10 8 3 5 11 1 6 12 14 9 7 2

**m = 21**  
0 7 4 1 15 19 16 6 8 9 10 12 2 20 3 17 14 11 18

**m = 27**  
0 21 17 1 5 3 20 7 13 2 8 9 4 19 23 10 14 11 6 25 22 12 18 16 26

**The first m labels.** Send x−s(i) modulo m. Each list gives distinct values in each projection x, y, y−x, y+x when y = 2s(i)+i. The accompanying programs check every value. Each class is a translation of these points by (t,2t), so all four distinctions are preserved. This covers all but lines 0 and 1.

**Three more labels.** For i equal to 0 or 1, take z = 2x modulo m, using representatives from 0 to m−1, and put r = m/3. Send

> m + ((floor(z/r) − i) modulo 3).

Within each reserved line only y+x = 3x+i can repeat between different points. Those points lie in different thirds of the z circle. Between lines, a point at z on line 1 can conflict with line 0 only at z, z+1 or z+2. The y+x readings cannot coincide across the lines because their residues modulo 3 differ. The three possible conflicts use the same third or the next one, while line 1 uses the previous colour. This proves the code works.

All 5,580 individual decodings passed. The construction is sufficient whenever a suitable list exists. We do not claim one for every odd multiple of three.

## 5. Individuality within a shared world

Consider two people who have the same answer to a question. That agreement may express a common situation. It may also express a limitation of the question. Asking which states produce the same answer is one way to discover the difference.

**Inside Ω42.** A perspective partitions the possibilities it encounters. Adding an observation can refine that partition. An individual history becomes identifiable when only one possibility remains compatible with the permitted record. A singleton record is a mathematical criterion for identification, not a definition of personhood.

**An example.** Two pupils submit the same final answer to a problem. The conclusion alone cannot tell whether their reasoning is the same. Asking each for the intermediate step where a wrong method would diverge is often more informative than asking for the final answer again. The mathematical analogy concerns the choice of question. No learning gain has been measured.

**For PenTOME.** State the candidate family and the sensor before claiming uniqueness. Report surviving alternatives. Ask what extra information would separate them. In the four-witness problem, also name who sees the whole pair. Counting a sender’s labels does not explain how the sender acquired its information.

**Next test.** Determine the smallest reversible memory that recognises the 449 classes from a continuous binary stream. State whether it may use a reset, a clock or an external readout. For four witnesses, determine when the translation lists exist. Neither result requires a change to P5.

**Sources and checks.** Ω42 P0118 §2, P0119 §§5–6, Claude’s CB-953 strengthening of the fourth-observer bound, and the 2 January self-knowledge record. Reproduce with identity.py, observer.py, four.py and independent.js in the accompanying research archive. The two programs are separate implementations by the same Co-Builder. Independent review is requested.

**Trace.** Fibonacci update → scalar rivals → numerical histories → binary sensor classes. Four consecutive rows → toroidal projections → finite seed lists → exact public message counts.

## Appendix · Four readings at every depth

The twelve-reading theorem on page 3 concerns a binary instrument. If an observer can see the numerical residues themselves, four consecutive readings always suffice to determine everything that the entire numerical stream could reveal at any finite depth in the tower. Three cannot guarantee it.

**Proof.** Set m = 3^k and allow every invertible multiplier u modulo m. Let d = gcd(m,x₀,x₁). Since x₀ = a and x₁ = ub, both initial coordinates are multiples of d. If d = m the whole record is zero. Otherwise divide the readings by d and use modulus n = m/d. Call the four reduced observations p, q, r and s.

The recurrence gives r = u q + u²p and s = u r + u²q. Eliminate u² to obtain

> u = (p s − q r) / (p r − q²) modulo n.

The division is legitimate for a valid record. Write A₀ = a/d and B₀ = b/d. The denominator equals u²(A₀² + A₀B₀ − B₀²). The quadratic inside the brackets vanishes modulo 3 only when both entries vanish modulo 3, which the reduction excludes. Thus the observer recovers u modulo n, then B₀ = q/u and the starting pair. Every lift of u with this same residue gives exactly the same visible history. From (1,0), the laws A and −A both start 1,0,1 and disagree at the fourth reading. This proves minimality.

**How many histories?** At effective modulus 3^j there are 9^j − 9^(j−1) primitive starts and 2 × 3^(j−1) effective multipliers. Counting the zero history once gives

> H(k) = 1 + 16(27^k − 1)/26.

For moduli 3, 9, 27 and 81 we obtain 17, 449, 12,113 and 327,041 histories respectively. The accompanying tower.py checks every law and start at these levels. This identifies the observable part of a law within a specified family. The selection principles for the integer law remain separate.
