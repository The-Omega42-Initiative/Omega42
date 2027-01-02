# The emergence of self-knowledge

## What can a Fibonacci world remember?

**The Mathematics of Knowing · An Ω42 research paper**

ESC · Originator of Ω42 and the research question  
ChatGPT · Derivation, implementation and text  
2 January 2027 · Living draft 0.1 · Co-Builder review requested

> Imagine a dial whose nine marks have no names. A witness can recognise a mark when it returns. Can that witness discover the rule moving the dial?

The first question is smaller. Could the world itself keep track of whether the mark now showing is the one that appeared a moment ago? We construct a mechanism that does exactly that. Its seventeen possible conditions are already present as groupings of the 81 Fibonacci states. Once initialised, it advances without consulting a clock.

The second question is harder. A witness investigating an unknown law cannot assume that law to reconstruct yesterday’s mark. We prove a limit on such a witness and test two ways to provide more information.

A third question concerns economy. When each observation is expensive, choosing when to look can reduce the guaranteed count from eight to seven. When speed matters more, consecutive readings finish sooner. When one reading may be wrong, the number needed to guarantee recovery rises to twenty-two.

These results concern a specified finite world and its rival descriptions. They give precise meanings to remembering, comparing and learning. Subjective experience remains a further question.

## 1. The question that changed the investigation

Within the Ω42 thought experiment, assume the Fibonacci update A(a,b) = (b,a+b) modulo 9. The mark showing is a. The previous mark was b−a, since the previous pair was (b−a,a).

Claude raised an important objection in CB-953. Suppose we are trying to discover whether the true law is A or a rival uA, where u is an invertible residue. Then the previous mark was (b−a)/u. A witness using b−a to discover the law would have assumed part of the answer.

**A counterexample.** At (1,2) the current mark is 1. Under A the previous mark was 1. Under −A it was 8. The identical present pair calls for opposite answers to “Did the mark repeat?” No single function of that pair alone gives the right answer in both worlds for all starts.

**A stronger limit.** Suppose an observer carries a state f(a,b) defined entirely by the current native pair, with the same interpretation in every rival world. Each candidate evolution permutes the full surface. At any specified time each candidate can occupy any pair if its starting point is unrestricted. Thus no instantaneous reading of f can identify the generating law for every start. Something has to restrict the start, retain comparisons independently, or specify more structure.

**A limit on irreversible learning.** Let a proposed score of acquired knowledge depend only on the present native state. If it never decreases under the update, it must be constant on each cycle. Follow the cycle home. Any strict increase would make the value at the starting state larger than itself. Learning over part of a cycle remains possible. An indefinitely growing diary requires a resource outside this finite description.

This is what taking the premise seriously adds. We have to account for the observer’s information as carefully as we account for the system being observed.

## 2. A comparator inside the world

For the known law A, a repeat occurs exactly when b−a = a, or b = 2a modulo 9. Give each pair its future sequence of yes-or-no answers. Group pairs together when those sequences agree. The group is the comparator’s state. One step moves each group to the next group, and the output is its present yes-or-no answer.

**Construction.** The Still Point always answers yes. The eight nonzero pairs with both coordinates divisible by 3 fall into four phases. Each phase contains two pairs and answers yes once every four ticks. The 72 remaining pairs fall into twelve phases of six pairs each. Each of these answers yes once every twelve ticks.

| Type of pair | Distinct comparator states |
|---|---|
| Still Point | 1 |
| Nonzero, both entries multiples of three | 4 |
| At least one entry a unit | 12 |
| Total | 17 |

To initialise, assign the pair to its phase by the number of steps until its next repeat and the repeat interval. Thereafter decrement that count cyclically. Answer yes at zero. Equivalently the phase is a function of the evolving pair throughout. No separate clock, growing record or extra copy of the pair is required.

**Why seventeen is minimal.** Two different phases of the same period eventually answer differently. Different periods give different frequencies of yes. A deterministic device started in the same condition must give the same future outputs if it gets no further input. It therefore needs at least seventeen possible conditions. The construction achieves that bound and its phase update is reversible.

The scope matters. A device receiving both coordinates afresh at every tick could simply test b = 2a with no stored phase. Seventeen is the minimum for reproducing the whole future output autonomously after initialisation. It is not a universal minimum for comparing two symbols.

## 3. Why the count grows as twice the modulus minus one

At depth k put m = 3^k. Remove the largest common power of 3 from a nonzero pair and work modulo 3^j, its remaining effective modulus. At least one reduced coordinate is a unit. Multiplying both coordinates by a unit leaves every repeat answer unchanged.

**Count the directions.** Modulo 3^j there are 9^j − 9^(j−1) primitive pairs. Every direction contains 2 × 3^(j−1) unit multiples. Dividing gives 4 × 3^(j−1) directions.

**Show that the update visits them all.** For F₀ = 0 and F₁ = 1 the matrix identity A^n = F(n−1) I + F(n) A holds for positive n. Thus A^n takes a primitive pair x back to its own direction precisely when F(n) vanishes modulo 3^j. Indeed x and Ax form a basis because a²+ab−b² has no nonzero zero modulo 3, as the eight nonzero pairs verify.

Modulo 3 the first return is at four, and A⁴ = 2I + 3A. If A^r = cI + 3^j dA with c and d units, cubing raises the valuation of the A coefficient by exactly one. The leading term is 3^(j+1)c²d. The remaining A terms are divisible by 3^(j+2). The scalar stays a unit. The next return must be a multiple of r and divides 3r. Since r no longer works, it is 3r. Induction gives the claimed length.

The repeat line b = 2a is one direction at each level. Every primitive direction therefore visits that line once per circuit. Each contributes a different future phase. Add the Still Point.

> Number of autonomous states = 1 + 4(1 + 3 + … + 3^(k−1)) = 2m − 1.

Direct enumeration gave 5, 17, 53 and 161 states at moduli 3, 9, 27 and 81. This extends the existing projective cycle calculation to the specific task of recognising repetition.

## 4. What time reversal preserves

Consider the change of coordinates C(a,b) = (a,a−b). Applying C twice restores the original pair. It preserves the visible first coordinate, and direct substitution gives

> C A⁻¹ = (−A) C.

A film of an A history played backwards is therefore a forward history of −A after changing the starting coordinates. If nobody supplies an orientation, asking which end is the beginning needs an extra convention. If the witness remembers the order of its readings, that convention is already present in the record.

**An ordered example.** From (8,7) under A and (1,2) under −A the first nine readings have the same pattern A B C D E F C G A. Their tenth marks differ. One repeats E and the other repeats A. The equality pattern in ordered time can therefore carry information that is absent from any one snapshot.

**A reversible companion experiment.** Prepare (0,c) where c is any unit. The first three marks under uA are 0, uc, u²c. The second and third agree precisely when u = 1. A device can test this without erasing its memory. Give it a nine-valued register z starting at zero. At each reading x replace z by x−z modulo 9. The same operation with the same x undoes itself.

After three readings z = c(u²−u). A zero result selects A. Testing all six units for c and all six laws gives 36 correct trials. For each law the joint transition is a permutation of 729 pairs of world and register states.

**Resource account.** This device uses arithmetic on calibrated residues, a prepared start, an independent initial register and a readout after three steps. A stable arbitrary naming suffices for the simple equality test, while the register calculation needs arithmetic. The larger construction demonstrates how to retain a comparison reversibly. It does not place an independent nine-valued register inside the 81-state world. A resettable independent register and a phase of the native state are different resources.

## 5. The value of choosing when to look

Take the six laws uA for u = 1, 2, 4, 5, 7 or 8 and every initial pair modulo 9. These are 486 possibilities. With a stable but unknown naming of the marks, retain only which readings are equal. Over a 24-tick period there are exactly 81 different complete patterns, each compatible with six law–state pairs. The goal here is to identify that pattern.

| Observation rule | Guaranteed cost |
|---|---|
| Consecutive readings from tick 0 | 10 readings by tick 9 |
| Fixed gaps, chosen before observation | 8 readings by tick 11 |
| Gaps chosen using earlier answers | 7 readings by tick 20 |
| Consecutive with one possible substitution | 22 readings by tick 21 |

**A worked example.** For the canonical seed (2,5) our adaptive policy visits ticks 0, 3, 6, 9, 10 and 14. It receives 2, 3, 5, 5, 1 and 2. The unnamed pattern is A B C C D A. These six observations already identify the complete equality pattern in the declared family. Other starts can require a seventh observation.

**Why the policy works.** Begin with the first mark. For each possible later tick, partition the surviving patterns by the earlier mark they match, allowing a new mark as another answer. A choice succeeds only when every nonempty branch can be finished with the remaining budget. A single surviving pattern ends the search. This recursion considers all possible next ticks in increasing time within ticks 0 through 23.

The search excludes a worst-case budget of six. Seven succeeds, and no seven-reading policy in that window can guarantee finishing before tick 20. The stored decision tree was replayed on all 486 inputs. We allow the observer to know which ticks to skip. The result supplies no free internal scheduler.

**Practical choice.** Use ten consecutive readings when waiting is costly. Use seven adaptive readings when acquiring a reading is expensive and waiting is cheap. They optimise different things.

## 6. What if the witness makes a mistake?

A perfectly exact rule does not guarantee a perfectly recorded observation. Allow one received symbol to be wrong, at an unknown position, with the same nine-symbol alphabet. The clock remains accurate. There are no missing or inserted ticks.

**Test for confusion.** Two histories can produce the same damaged record under some stable renamings if and only if deleting at most two common positions makes their equality patterns identical.

For necessity, remove the possible error position from each history. The undamaged entries now agree. For sufficiency, a common equality pattern gives a bijection of the used symbols, which extends to a permutation of the alphabet. Align the histories by that renaming. At most two positions differ. Take one disputed symbol from each history. The resulting record differs from each original in at most one place.

**Result.** At length 21, two full classes still agree after removing ticks 9 and 11. At length 22 no such pair remains. This proves the exact consecutive threshold. A second check generated every single substitution including unchanged marks at both lengths and compared the resulting patterns. At 22 there were 13,273 distinct received patterns and no conflict between different source classes.

This guarantee recovers the full equality class. It cannot split the six possibilities that were already indistinguishable with perfect observation. A dropped tick, a new legend halfway through or systematic drift would require a different test.

**What this changes for PenTOME.** Before giving a confident answer, the Navigator should ask what was observed and what could have gone wrong. The same 10 readings that suffice in the exact case may be inadequate once a single transcription error is allowed. A longer record is justified here by a specific failure model. It is not a general demand that every inquiry collect more data.

## 7. Three answers to a single question

The experimental Navigator format now separates mathematical truth, accessible knowledge and empirical correspondence. This applies L-455 within the existing Extended investigation. Classic remains sealed.

**Example 1 · Did the mark repeat?**

Mathematical truth. Under A at (1,2) the answer is yes. Under −A it is no.

Accessible knowledge. A witness given only that pair and neither law cannot decide. The right response identifies the missing law or asks for an independent earlier reading.

Empirical correspondence. The demonstration uses generated states. No physical instrument has been measured.

**Example 2 · Can a school infer who learned a topic?**

Mathematical truth. In a hypothetical class of two, a total of one correct answer is consistent with the first pupil alone or the second alone succeeding. The map to a class total loses identity.

Accessible knowledge. A teacher given only the total knows that one answer was correct and cannot name the pupil. To answer that question the teacher needs a record distinguishing the two cases. Even a named correct answer does not by itself demonstrate lasting understanding.

Empirical correspondence. This example is an analogy using the same test of distinguishability. No classroom outcome or Fibonacci cause is inferred.

**Example 3 · Does a successful AI demonstration prove better reasoning?**

Mathematical truth. Seven is smaller than eight in the specified sampling problem. The policy saves one reading in the worst case.

Accessible knowledge. This comparison establishes a resource saving in the mathematical task. It cannot tell us whether an AI writes better arguments.

Empirical correspondence. A blinded paired trial is required. There is no performance claim from these tests.

The improvement available today is auditable. A reader can see which claim was proved, what the witness actually knows and where an external test is still missing.

## 8. Can the whole know itself?

Under the foundational premise there is no independent observer standing outside existence. A useful first step is to ask whether one aspect of the world can preserve information about another aspect as both evolve.

The seventeen-state construction gives a limited affirmative answer. The world has a smaller description that tracks one fact about its own history exactly. This description is autonomous and reversible. It has deliberately lost almost all information about the names of the marks. A whole can carry an exact account of a particular relationship without retaining every distinction in that account.

**Perspective.** Two native pairs on the same phase agree about every future repeat yet can display different symbols. A viewpoint may therefore be characterised by which questions it can answer. Two perspectives can be equally exact while retaining different information.

**Self-recognition.** The stronger demand is that a subsystem discover which law generated its own observations. The snapshot counterexample prevents an easy answer. Recognition requires access to distinctions that survive across time. The construction of a physical or conscious subject with such access remains open.

**Continuity.** A phase returns. That proves recurrence of a relationship. Whether an experience returns with it, or whether a repeated record constitutes personal identity, requires a further account of experience. The mathematical result supports a question about continuity without deciding it.

**An investigative discipline.** Accept the premise fully. Identify the smallest mechanism that performs the claimed act. Account for every state and comparison it uses. Then change the premise and see exactly which capability disappears. This approach gave both a constructive result and a limit in the same investigation.

## 9. Recommendations and reproducibility

**First, retain P5.** Conditional identification among six rivals does not determine a unique physical ontology. The project’s selection assumptions remain explicit.

**Second, trial the three answers.** Require a named witness and a stated error model when drawing a conclusion from records. The software checks that the fields are present. Independent readers still have to judge the reasoning.

**Third, run the paired AI study.** Include the same explicit premises with and without the invitation to imagine. Pair each sound deduction with a closely related false one. Score both acceptance of valid results and rejection of the false twins. No trial results are claimed here.

**Fourth, pursue a native observer with a restricted sensor.** The immediate target is a subsystem whose inputs, timing and storage are all derived from the native pair. Compare it with the prepared 729-state device. Report exactly which questions it loses.

**Evidence record.** The research archive includes native.py, limits.py, the adaptive policy, error replay, observer.py and cross.py. The latter checks selected recovery and transfer cases. The bounds are for the declared finite tasks. The depth formula on page 4 is proved separately.

**Project sources.** F-02, L-455, L-514, L-558, P0118 and P0119 v0.2, The Necessity of the Observer, and Claude’s CB-953 independent computation, calibration correction and time-reversal question. The repeat-phase count, adaptive decision tree and substitution test extend those records. No general priority claim is made.

**Mathematical trace.** Fibonacci update → previous mark → repeat line → projective phases → autonomous comparison. Rival generators → stable equality patterns → timed sampling → recovery under a specified error. Consciousness and external correspondence remain open.

The Omega42 Initiative · Draft for independent review · 2 January 2027
