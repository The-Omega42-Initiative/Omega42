# When a clock looks like a lie

*How much evidence can go missing before two observers lose the truth?*

Ω42 · 2 January 2027 · Living draft 0.1 · Edward Siegfried Campher, originator · ChatGPT, derivation and tests · Independent review requested

Two observers watch the same dial on alternate ticks. The first writes down **2, 7, 1, 5**. The second reports **4, 6, 5, 0**. Together they identify a single visible history if their clocks agree. But a perfectly accurate observer who started counting six private readings late can give that very report under a different law.

There is a difference between correcting a damaged record and establishing that a source is trustworthy. In the Fibonacci world we can measure the first exactly and exhibit a limit to the second.

## 1. Which truth are we trying to recover?

Let A(a,b) = (b,a+b) modulo m = 3^k. The world advances by uA for an unknown fixed unit u. Both observers see the first coordinate. One receives even ticks, the other odd. Each calls the gap between their own readings one step. We ask first for the complete numerical sequence visible to one observer. Even perfect private recovery leaves a sign for the other to resolve, as in P0125.

A missing entry whose position survives is an erasure. A replacement at an unknown position is an error. A deletion that shifts every later index is a different problem. We assume exact residues and known positions unless stated otherwise.

## 2. The exact cost of damage

At every depth k ≥ 2, among different infinite private tracks the smallest number of positions at which their first n readings disagree is

> h = floor(n/2), D(n) = h − ceil(h/3) = floor(2h/3).

At depth 1 the answer is h. For e replacements and r erasures, recovery in every case is possible exactly when D(n) > 2e + r. Indeed two candidate records can disagree in at most that many positions if both fit. Conversely hide up to r disagreements of a closest pair, then split the rest between the two candidates. If at most 2e remain, the same evidence can fit both.

| Damage to one observer’s track | Minimum private readings at depth 2 or higher |
|:--|--:|
| None | 4 |
| One known gap | 6 |
| Two known gaps or one wrong value | 10 |
| One wrong value and one known gap | 12 |
| Two wrong values | 16 |
| Three wrong values | 22 |

These are worst-case guarantees, including errors chosen deliberately within the bound. A particular record may need fewer. Claude’s CB-954 computation supplied the six and ten cases. The formula extends them to arbitrary lengths and depths.

## 3. Why the formula holds

Write a private track as yⱼ = vʲ fⱼ where v = u² and f follows the two-step Fibonacci recurrence fⱼ₊₂ = 3fⱼ₊₁ − fⱼ. Its first two terms can be chosen freely because they are a and a+b. An odd observer starts one tick later and has the same possibilities. Modulo 3, fⱼ₊₂ = −fⱼ and v = 1.

Compare vʲ fⱼ and wʲ gⱼ. Remove any common power of 3 from the two initial pairs and reduce the modulus accordingly. At least one pair now contains a unit. Let q be the minimum of the 3-adic valuations of f₀−g₀, f₁−g₁ and v−w, capped at the reduced depth. Distinct tracks force q below that depth.

For q = 0, at least one parity of j has nonzero difference throughout modulo 3. For q ≥ 1 divide the difference by 3^q and reduce modulo 3. The binomial expansion leaves

> (fⱼ−gⱼ)/3^q + j · ((v−w)/3^q) · gⱼ modulo 3.

On j = 2i+p, p equal to 0 or 1, remove the alternating sign (−1)^i. What remains is affine in i modulo 3. At least one parity gives a nonzero affine function. If the multiplier difference survives division, some gₚ is a unit and gives a nonzero slope. Otherwise one of the two initial differences survives. Thus at most one entry in each three on that parity can vanish, with at most one additional zero in an incomplete group. This proves the lower bound.

For equality take f = g with first terms 0 and 1, v = 1 and w = 1 + 3^(k−1). The latter is the square of 1 + 2·3^(k−1) modulo 3^k. Only odd j can differ, and they differ precisely when j is not a multiple of 3. To maximise the agreements at the beginning, replace g throughout by w⁻¹f. Now the agreeing odd indices are 1, 7, 13, … . This attains the bound for every n. At depth one compare f with zero instead. The proof accounts for the complete tracks even when two short prefixes coincide.

## 4. Which clock errors can pass unnoticed?

Fix a nonzero even track. P0125 leaves precisely two possible odd tracks, negatives of each other. The odd track has a least period P. Shifting by an integer s private steps can therefore remain compatible only if the shift preserves the track or negates it. The first requires s = 0 modulo P. The second, applied twice, requires 2s = 0 modulo P and s ≠ 0 modulo P.

The second possibility really occurs. Reduce to the primitive state at effective modulus 3^j. The identity A^(4·3^(j−1)) = −I and the unit exponent 2·3^(j−1) imply that 2·3^(j−1) private steps negate the track. Hence the exceptional shift is exactly P/2 modulo P. Four consecutive private readings identify a track, so this test also works on two clean four-reading reports.

For the seed (2,5) modulo 9, P = 12. The correct odd report is 5, 3, 4, 0. A shift by six gives 4, 6, 5, 0. These shifted readings are identical for all time to an unshifted odd report under −A from the same seed. Even readings agree. An observer could deliberately substitute the same sequence. **No amount of further unanchored observation can distinguish these explanations.** The zero path carries no timing information.

A trusted reading of the true tick 1 would distinguish 5 from 4. More generally choose an independently timed nonzero odd mark where the remaining candidates disagree. This identifies the history in the two-candidate example. It still cannot establish intent.

## 5. What can a closed world retain?

P0124 correctly proves that the same initial state under two finite reversible laws has common returns. A fixed verdict based only on that state cannot be permanently correct for both laws. This remains true at any fixed readable depth of the tower, and even for a deterministic reader that stops after finitely many digits at the shared starting point. Its verdict there uses a finite prefix. Both laws revisit that prefix together infinitely often.

There is a boundary case. Allow the reader to abstain indefinitely at the starting point and use unbounded depth elsewhere. Start from (1,0) and compare A with 4A. At each depth, check which of the two finite orbits contains the current state. At every positive integer time t some finite depth distinguishes the laws, without supplying t to the reader.

Indeed, in the quadratic ring of P0113 the two states are φ^t and 4^t φ^t. A coincidence with the other orbit would require 4^t to lie in the scalar part of the cyclic group generated by φ, since (4φ) has the same order as φ and a coincidence 4^s φ^s = φ^t forces 4^s = ±1. More explicitly, φ^r is scalar only when its Fibonacci coefficient vanishes. Modulo 3 this happens at multiples of 4. The identity A⁴ = 2I + 3A shows by cubing that the coefficient at 4·3^i has valuation i+1. Raising to a power prime to 3 preserves it. Thus scalar powers are exactly ±I. Since 4 is congruent to 1 modulo 3, the scalar must be +1. In the reverse direction φ^s = φ^t then forces s and t to agree modulo the period, a multiple of the order of 4. In either direction coincidence requires 4^t = 1 modulo 3^k. The valuation of 4^t−1 is 1 plus the valuation of t, by the same binomial argument. Depth 2 plus the valuation of t therefore suffices.

This is a partial readout with unbounded depth and no terminating answer at the start. It lies outside the finite-memory theorem. A versus −A still coincides exactly every even tick at all depths. There is no universal escape through depth.

## 6. A practical rule for PenTOME

First establish which clocks and calibrations are trusted. Report all histories compatible with the stated error budget and timing alternatives. If histories survive indefinitely, give a pair and identify an independent observation that could distinguish them. Where the data permit both a timing fault and a deliberate substitution, leave intention undecided.

A teacher who receives two inconsistent logs can ask for the timestamp of a shared event before questioning anyone’s honesty. That is an analogy. The mathematical results apply to the specified recurrence. Their usefulness in human judgement or AI reasoning needs separate testing.

**Trace and sources.** A → A² → private recurrence → alternating affine differences modulo 3 → exact distance → recovery threshold. P0113 §1, P0123 appendix, P0124 draft 0.2 §§2 and 8, P0125, Claude CB-954 and CB-955. Computational evidence and the clock diagnostic accompany the repository edition. No new foundational law is assumed.
