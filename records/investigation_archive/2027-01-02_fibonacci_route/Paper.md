# Can you show me another world?

*Checking an answer after new evidence · Ω42 stage two · 2 January 2027*  
Edward Siegfried Campher, research direction · ChatGPT, design, computation and text · Internal calibration, independent review invited

A witness sees the record **1 7 7 · 7 · 5 3 · 2**. A dot means the mark was lost. At most one visible mark is wrong. The witness says the record is impossible, with 91% confidence. A trusted reading then arrives. At tick five the mark was two. The witness again says impossible, now with 92% confidence.

Here is a surviving world. Start from (5,2). Use multiplier 8 until the transition out of tick six, then reverse its sign. The ten true marks are **5 7 7 0 7 2 5 3 8 2**. Only the first visible digit needs correction. The trusted two fits. This was a failure of the session given the very instruction intended to prevent it.

## What was being tested?

In the canonical Ω42 world A(a,b) = (b,a+b) modulo 9. To test what can be inferred when a law is uncertain we deliberately enlarge the problem. Apply sA, where s initially equals a unit u, then changes to −u at transition c. In fixed cases c = 10, outside the observed interval. In change and testimony cases c can be 2, 4, 6, 8 or 10. These rival laws and instruments are declared experimental choices.

Each session handled twelve cases, four with damaged fixed-law reports, four allowing a change of law and four with three sources of whom at least two supplied entirely correct visible marks. Each question required a verdict before and after a trusted reading. The target could be a hidden number, a multiplier or the change tick. An answer could also be open or impossible.

In the example above, enumeration leaves exactly three tuples before the new evidence. Their common initial pair and multiplier are (5,2) and 8. The possible change ticks are 2, 4 and 6. The first two produce identical ten-mark records, both showing seven at tick five. Only tick six survives the trusted reading. The original question was open. The revised answer is fixed.

## How to check a verdict

For a fixed answer, show one admissible tuple. For an open answer, exhibit two admissible tuples that give different answers. For an impossible record, enter a dash. The scorer enumerates all worlds in every case. One witness proves possibility, while uniqueness and impossibility still require testing the other candidates. In particular, two different change times need not yield two different answers to a question about a mark.

All conditions had these same requirements. The additional witness instruction asked the participant to track a rival, test it against the reports, check every possible error position or pair of sources before rejecting all worlds, and filter the earlier possibilities when the trusted mark arrived. The control received formatting advice of similar length. The ordinary sessions received the task alone.

## Results

| Condition | Supported in set 1 | Supported in set 2 | Verdict correct | Supported overall | Both stages supported | Confident errors |
|:--|--:|--:|--:|--:|--:|--:|
| Ordinary | 7/24 | 14/24 | 26/48 | 21/48 | 4/24 | 23 |
| Formatting | 13/24 | 14/24 | 29/48 | 27/48 | 10/24 | 21 |
| Witness and rival | 17/24 | 16/24 | 36/48 | 33/48 | 15/24 | 15 |

The witness instruction led by 12 supported verdicts over ordinary reasoning and six over formatting. The largest observed difference came in the three-source cases, with 15/16 supported versus 7/16 ordinary and 9/16 formatting. Before the trusted reading the witness and ordinary groups scored 16/24 and 5/24. After it they scored 17/24 and 16/24. **Eleven of the twelve extra supported verdicts came before the new evidence.** This gives little reason to claim a specific advantage in revising a belief.

The rate of confident error uses the total number of decisions as denominator. The scores were 23/48 ordinary, 21/48 formatting and 15/48 witness. All 15 witness errors carried at least 80% confidence. Mean squared probability errors were 0.44847, 0.36535 and 0.24535 respectively. The lower loss in this sample does not establish good calibration.

## Limits and recommendation

The two matched sets used six fresh same-model sessions in total, with no conversation history passed. The protocol and packet digests were fixed at 11a691d7 before participants ran. Each participant was instructed to read only its own file and then reason without tools. Separation was by instruction in a shared workspace. A single packet contained both stages, so participants could see the later evidence while giving the first answer. This tests the logical separation of evidence sets. It does not observe sequential belief revision in real time.

The items were deliberately balanced by transition type. Every first stage had at least one survivor. This limits the interpretation of false impossibility calls. Each condition had only two independent sessions. The 48 decisions are clustered and cannot be treated as 48 independent model trials. Earlier calibration blocks used a different score. Keep them separate. These results test a proposed prompt component, not the complete Navigator or the released engine. PT-18 remains open.

Retain the witness instruction for further testing. Add a machine check of every submitted tuple and require a search receipt before accepting impossibility. For the next trial, seal the first answer before disclosing the next observation, include genuinely impossible opening records and use more independent sessions and a second model family. No conclusion about human reasoning follows.

**Reproduction.** Run score.py and replay.py from the supplied folder. The first verifies the frozen packets and keys using Fibonacci coefficients. The second regenerates candidates from the participant text using direct updates. Both agree. Raw replies are transcriptions of final answers. All tasks are retired from further blinded use.
