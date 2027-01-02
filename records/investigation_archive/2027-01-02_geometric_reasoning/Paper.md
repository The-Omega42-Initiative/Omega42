# Which observation would settle it?

**Ω42 working paper · 2 January 2027**  
Edward Siegfried Campher, research direction. ChatGPT, experiment, software and analysis. Independent replication invited.

A witness reports that no world fits. Two worlds answer back. In delayed case 11 after the additional reading, the starting pair (2,4) and multiplier 5 still allow a switch at tick 6 or at tick 10. The respective marks at tick 7 are 2 and 7. Both worlds fit. Here geometry gives an objection that anyone can check.

## The Fibonacci construction

Begin with T(a,b) = (b,a+b) modulo 9. The first marks from (2,5) make a ring of length 24. A report of digit v at tick k locates the starting point in the set of positions bearing v rotated back by k for forward travel, or forward by k for reverse travel. A trusted report intersects the possible starts with that set. When at most one of three reports is wrong, take the union of their three pairwise intersections. Unknown direction requires two separate rings. Direction is a sampling convention.

When the law can change, keep a separate 9 by 9 seed plane for every allowed multiplier and switch time. In the earlier experiment the update is sT, with s changing from u to −u at c. These are declared variants. The first coordinate at tick j is a linear form on the seed plane. Begin with coefficient rows (1,0) and (0,1). Advance rows A,B to sB,s(A+B). Thus each report selects the seeds on which its row gives its digit. We compute these sets directly, avoiding division modulo 9. For a damaged string keep two sets for zero and exactly one disagreement. For conflicting witnesses take the union of the pairwise intersections of their fully matching sets.

Read the target across every surviving plane. Zero seeds means inconsistency. One target value means certainty even when seeds differ. Multiple values require rival witnesses. This extends the 29 December geometry-first criterion and the earlier witness investigation. It adds no axiom or uniqueness claim.

## Scientific Appendix · testing prompts

Six fresh same-model AI sessions each received one packet. Within each block the same twelve questions asked for all surviving codes and a verdict before and after a visible extra reading. Only the method instruction differed. Ordinary sessions could choose any strategy. The others were instructed to scan individually or rotate sets. They were instructed to read only the assigned packet and use no further tools. Instructions provided separation. We cannot observe compliance with an internal reasoning strategy. Responses were identical across conditions within each block, including confidence. Files preserve those identical final lines.

| Exact verdict and full set | Free choice | Arithmetic scan | Geometric rotation |
|---|---:|---:|---:|
| Known direction, one trusted clue | 24/24 | 24/24 | 24/24 |
| Hidden direction, three fallible clues | 24/24 | 24/24 | 24/24 |

Opening record 268b18b2 fixed the primary supported-answer score for block one. We added the second block after seeing the ceiling. All scores were also perfect under the stricter exact-set rule and all six changes per block were handled. These data cannot rank methods. Both stages were visible throughout. Each condition had one session per block. No speed, general benefit, private thought process or released package effect was measured.

The rotating set solver and scalar scan agreed on 20,000 additional stage checks in the known-direction family. The clock validator caught 144 deliberately altered inputs. These are program checks.

## Scientific Appendix · revisiting harder evidence

We reconstructed survivor sets from the report fields in three retired banks using the planes above. All 72 sets and verdicts matched the earlier keys. Of the original witness-prompt submissions 50 were supported and 22 failed, including 15 false impossibility claims. The original simultaneous blocks contributed 15 failures and the delayed block seven. The latter uses recovered witness replies as documented in the previous follow-up. The verifier can supply exact answers for this finite family. No participant received the corrections during that trial. This retrospective replay measures what a verifier could catch.

## Which mark should we ask for?

For each pair of surviving histories with different target answers, list the ticks where the marks disagree. A proposed observation schedule guarantees an answer exactly when it meets every list. Indeed a missed pair remains indistinguishable. Conversely every pair agreeing on the schedule must then agree on the target. An empty list proves that no such schedule works. This is a direct use of target constancy on observation fibres.

We searched all fixed schedules in ticks 0 through 9, excluding the target mark itself when applicable, allowing a trusted remeasurement. Of 24 initially open questions, 12 needed only one well-chosen tick, one required five (second bank case 12, ticks 1,3,5,7,9), and 11 admitted no guaranteed schedule. These guarantees assume the next observation comes from a surviving world. A particular reading can still settle a question without a guarantee.

In delayed case 10 the seed is (3,0). Every state stays divisible by three. Multipliers 1 and 4 therefore act identically forever, since their difference is 3. The same holds within each residue class modulo 3. This ambiguity survives even beyond the ten-tick window under the unchanged law. A longer record cannot distinguish those multipliers. A different seed could.

**Recommendation.** Give the Navigator a choice among an exact answer, a separating observation, an explicit indistinguishable pair, or a statement that the search is unfinished. Preserve inconsistent evidence as its own outcome. Next compare the same difficult cases with and without the executed verifier on fresh banks. Measure corrections, newly introduced errors, effort and confidence. Keep PT-18 open.

## Reproduction

Run bash replay.sh here with Python 3 and the sibling 2027-01-02_fibonacci_route archive at cc584402. Packets p,q,r and hp,hq,hr correspond in order to ordinary, scalar and geometry replies. Results include actual examples. The harder block and the schedule analysis are exploratory. The controls test discrete orbit geometry only. Penrose geometry and general spatial reasoning remain separate questions.
