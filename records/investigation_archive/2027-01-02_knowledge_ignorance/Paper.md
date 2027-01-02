# The Geometry of Knowledge and Ignorance

*An Ω42 living paper · 2 January 2027 · Draft for independent review*  
Edward Siegfried Campher, research direction · ChatGPT, investigation, proofs and software

## What did the observer miss?

Two witnesses follow the same changing Fibonacci world. One resolves a question from a recording. The other, watching from now onward, can never settle it. How can a small part of the past contain more information about the law than the entire future?

In one of our test cases the world starts at (4,6). Its multiplier is 7 modulo 9. It can change sign at tick 2, 4, 6, 8 or remain unchanged. The first marks under the five possibilities are shown below. Read from left to right, starting at tick zero.

| Change | Marks through tick 11 |
|---|---|
| 2 | 464223541048 |
| 4 | 464723541048 |
| 6 | 464726541048 |
| 8 | 464726551048 |
| Never | 464726551041 |

The last two histories agree through tick 10. Tick 11 separates them. Yet the first four histories have already merged by tick 8. An observer starting at tick 10 can separate the last history from the rest, but has lost the chance to distinguish the first four. A recorded mark at tick 3 distinguishes the first two forever.

The question an observer can answer depends on what survives in the record.

## I. Begin with the Fibonacci world

The native step is T(a,b) = (b,a+b) modulo 9, or modulo 3ᵏ at depth k. The first mark is a. The next is b. With both marks we know the entire pair. If we observe only at ticks zero and four, the second observation is 2a+3b. At depth two this leaves three possible values of b. For example (2,1), (2,4) and (2,7) each give marks 2 and 7.

Would observing every fourth tick indefinitely close the gap? No. T⁴ sends (0,3) to (0,6) modulo 9 and sends (0,6) back to (0,3). This difference never appears in the first mark at those ticks. A single look at tick one separates all three.

This is a native example of lasting ignorance created by a choice of observation times. No alternative law is needed. The premises are the step, the observable and the permitted times.

## II. What knowledge means here

Draw a point for every admissible history. Group points together if the observer receives identical records. The group containing the actual history is its fibre. A target is known exactly when it has one value throughout that nonempty fibre. The state itself can remain uncertain. Two different targets on the same fibre certify ignorance. An empty fibre signals conflicting premises or evidence. An unfinished search cannot certify any of these results.

A reliable additional reading subdivides a fibre. To plan a measurement, compare every pair giving different target answers. Write down the observations on which they disagree. A fixed schedule succeeds exactly when it includes at least one entry from each such list. If a list is empty, even an adaptive observer receives identical replies in those two histories, chooses the same next question and cannot separate them.

Where every list is nonempty, a finite bank always admits a finite separating schedule. A particular answer may become known sooner. The results below ask for a guarantee over all remaining histories.

## III. The eleven unresolved questions

We revisited the 24 initially open cases in three retired test banks. A and B are the two simultaneous blocks. C is the delayed block. We retained their opening evidence and allowed reliable remeasurement, excluding the first-coordinate answer itself when that was the question. Our schedules assume accurate new measurements from a surviving history.

The experiment uses declared variants of the native law. The step is sT where s is a unit u until time c and −u thereafter. A switch at c affects the transition from c to c+1. The main extension takes c=10 to mean no switch, consistent with the unchanged condition. The ten-tick questions alone cannot fix that continuation.

| Among the 11 without an original guarantee | Number | Cases |
|---|---:|---|
| A longer first-mark archive suffices | 1 | B10 |
| First marks remain insufficient. Access to the second coordinate in the record suffices | 8 | A1, A2, A3, A6, B1, B5, C1, C11 |
| Even the full pair history leaves a law unresolved | 2 | B8, C10 |

The extended first-mark archive therefore settles 14 of 24, including the original 13. Both coordinates settle 22. First marks from tick 10 onward alone settle only nine. An added sensor helps only if the relevant earlier readings are accessible. For a withheld first mark the second coordinate can give closely related information. This is an explicit change of instrument.

Under the alternative convention that every c=10 switches at tick 10, A6 and B10 exchange roles and the 1/8/2 counts persist. Future-only guarantees rise to eleven. These differences are consequences of the continuation, beyond the supplied evidence.

**Why the check reaches forever.** T²⁴ is the identity modulo 9. Every unit raised to the 24th power is one. From tick 10 on, each candidate follows a constant multiplier, so a whole 24-tick tail suffices. We checked an additional endpoint and a repeated period.

**A genuine obstruction.** At (3,0), multipliers 1 and 4 act identically because every future coordinate remains a multiple of three. The same obstruction pairs 2 and 5 at (0,3). Full access to the evolving pair cannot distinguish these laws. If allowed to apply the same initial law to the seed (0,1), the first mark after one step is u. This controlled intervention assumes a reproducible law and the power to reset the seed.

## IV. How much can an observer save?

Here we leave the damaged records and consider the entire declared family. At depth two there are 81 seeds, six units and five choices of change time including no change. The 2,430 descriptions give 2,081 distinct infinite first-mark histories. Both coordinates give 2,241 distinct histories. These are counts of distinguishable records. No probability distribution over descriptions is assumed.

For perfect first marks at ticks 0 through 11, the goal is to identify the entire observable history. Each look costs one. The observer remembers all answers. We charge neither computation nor elapsed time.

| Access rule | Exact worst-case number of looks |
|---|---:|
| Commit to all ticks in advance | 8 |
| Choose later ticks after seeing earlier answers | 6 |
| Query the recording in any order | 5 |

The difference between eight and six measures the value of responding to evidence in this task. The difference between six and five measures the value of revisiting earlier moments. Five suffices to identify a record even when two descriptions remain forever indistinguishable.

For B12 alone, within the original ten ticks, five fixed looks fall to four adaptive archive queries. In B10 with the extended archive, four fall to three. Real-time inquiry has its own constraint. Once a moment has passed it cannot be selected again.

## V. Mathematical appendix · eight fixed readings at every depth

**Theorem.** For the family with sign change at 2, 4, 6, 8 or never, all seeds and all units modulo 3ᵏ, k ≥ 1, the minimum number of predetermined first marks that identifies the infinite first-mark history is eight. Ticks 0, 1, 2, 3, 5, 7, 9, 11 suffice. The lower bound permits arbitrarily late ticks.

**Sufficiency.** Write s for the final multiplier. The initial multiplier is −s if there is a change. Since every change time is even, the mark at j is the first coordinate of sʲTʲ(a,b), with its sign reversed only for odd j before the change. Thus the first four odd ticks contain every possible exception.

Write A=x₀ and B=x₂=s²(a+b). Their common divisibility by 3 is exactly that of the seed. If both vanish, so does the seed. Otherwise divide out their common power of three and work at the resulting modulus m=3ʳ. At least one of A,B is now a unit. The unknown s need only be recovered modulo m.

With F₀=0 and F₁=1, for j=9,11 the mark equals

**Pⱼ(s) = −Fⱼ₋₂ A sʲ + Fⱼ B sʲ⁻².**

Modulo 3, s²=1, so b=B−A is known. Both odd marks are s times the corresponding ordinary Fibonacci marks modulo 3. The two ordinary marks cannot both vanish there. Their separation is two ticks and F₂=1. Hence s is determined modulo 3.

To lift from 3ⁿ to 3ⁿ⁺¹, replace s by s+d·3ⁿ. The new digit of Pⱼ changes by d times its derivative modulo 3, by direct binomial expansion for n≥1. At j=9 this derivative reduces to 7F₉ B, and at j=11 to −11F₉ A. Since F₉=34, at least one is nonzero modulo 3. Exactly one next digit fits the true readings. Induction gives s modulo m and b=B/s²−A. The four possibly exceptional marks were measured directly. Every other mark now follows. Restoring the removed power of three completes the proof.

**Necessity.** Each of ticks 1,3,5,7 is indispensable. Hold s and the seed fixed, and compare adjacent cutoffs in 0,2,4,6,8, where zero denotes no exception. Only the intervening odd mark can differ. Choose a seed making it nonzero, possible by invertibility.

At least two odd looks at or after 9 are needed. Compare a change at 8 with no change, keeping the same initial multiplier and seed. Only later odd marks differ in sign. If there is just one such look, choose a nonzero seed giving zero there. Two ticks later its mark is nonzero by invertibility. With no such look separation also fails.

At least two even looks are needed. Compare unchanged worlds (seed v, unit u) and (seed −v, unit −u). All odd marks agree. All even marks are opposite. A nonzero seed can make any single chosen even mark vanish, while another even mark differs. Two is invertible. The three disjoint requirements add to eight.

The adaptive numbers six and five are computer-assisted results for modulus 9 and the stated twelve ticks only. They are separate from this theorem.

## VI. What remains hidden even in an infinite record?

At effective modulus m, a primitive seed has at least one coordinate indivisible by three. After recovering the seed and final unit, the five possible histories differ only by signs on successive odd marks. Adjacent cutoffs coincide exactly when the intervening ordinary mark is zero. Two consecutive odd marks cannot both vanish. Thus each indistinguishable group among the five has size at most two. Each of the four exceptional positions vanishes for exactly 2m/3 primitive seeds, by invertibility.

There are m²−(m/3)² primitive seeds and 2m/3 units. The number of distinct primitive first-mark histories is therefore

**5 · [m²−(m/3)²] · (2m/3) − 4 · (2m/3)².**

For m=3 and 9 this gives 64 and 2,016. Add the single zero record to get 2,081. For the full pair, any nonzero primitive state reveals the next multiplier by comparison with T of that state in a unit coordinate. This determines the change time and initial unit at effective depth. The corresponding total is 1+80+2,160=2,241.

## VII. Philosophical reading

Inside the thought experiment, an exact answer can exist before any witness has access to it. The witness can also know a proposition exactly while remaining unable to identify its world. In a third situation, a witness can prove that a distinction will never reach its instrument. This proof is itself knowledge.

The practical question for a conscious observer is then specific. Should I wait, retrieve a memory, ask another witness, change the instrument, or change the experiment? A map of ignorance has value because these actions are different. Calling a hidden feature unknowable without naming the permitted observations discards that distinction.

This is an interpretation of the Fibonacci constructions. Whether people or AI systems use such choices effectively requires observed behaviour. The counts here establish no psychological, physical or AI performance claim. They do not revise the selection proof for the native Fibonacci law.

## VIII. Reproduction and next experiment

For a candidate set S, every allowed tick partitions S by its possible digits. The worst-case cost is zero for a resolved target. Otherwise minimize one plus the largest child cost over informative ticks. In live mode remove all ticks through the chosen one. A nonresolved set with no informative tick has infinite cost. Induction on set size proves the recursion. The programs check feasibility at successive budgets and separately minimize cost from Fibonacci coefficients. They replay all 2,081 histories in each mode.

Run bash replay.sh in the investigation folder with the sibling 2027-01-02_fibonacci_route archive available. The census independently recomputes the fixed schedules and horizons. The audit also checks the primitive formula at modulus 27. Banks are retired. No sealed trial material was used.

This extends P0118, P0119, P0123–P0125, CB315, CB699, the 29 December fibre criterion and the geometric reasoning archive at f1c3ca43. Earlier eight-look results have different targets. No external priority is claimed.

For PenTOME, attach to each open answer the target, allowed observations, time window, surviving rivals, and either a separating plan or a pair that no permitted observation separates. Keep incomplete search explicit. Test that recommendation on fresh problems where access to the past, the next reading and the option to intervene are varied independently.
