# The Geometry of Autonomous Intelligence

*How an investigator can find a reason to doubt its own answer*  
Ω42 living paper · 2 January 2027 · Draft for independent review  
Edward Siegfried Campher, research direction · ChatGPT, mathematics and implementation

## The last mark was zero

Start at (1,6). Read the first coordinate after each of nine steps.

**6  7  4  2  6  8  5  4  0**

Among the six constant unit multipliers of the Fibonacci step, exactly one fits. It is 1. The investigator could announce that the law stayed constant. It would be wrong in our demonstration.

The last transition used 8, equivalent to −1 modulo 9. Multiplying zero by either value leaves zero. The observer has a perfect fit and a blind spot in exactly the place where the change occurred.

The investigator asks a new question. What would the ninth mark have been if the same sequence of transitions had acted on the pair (5,7)? This is an actual phase of the canonical cycle. The ordinary ninth mark from this pair is 1. The controlled experiment returns 8. The original explanation fails.

When all nine multipliers are allowed to vary, this same initial record permits 54 schedules. The executable investigator asks at ticks 1, 5 and 9, starting separate copies from (3,1), (4,5) and (5,7). Their replies are 1, 1 and 8. The only surviving law for these transitions is eight ones followed by an eight. No statement about tick ten follows.

## 1. What the investigator does for itself

The investigator receives a target, permissible laws, known seed, evidence, available experiments, cost limit and fault allowance. It locates ambiguities, constructs rival explanations, chooses discriminating observations, calls the supplied observation function, checks the answers and revises its working explanation. It records whether the simplest remaining account is constant, has a single permitted switch or requires a more general schedule. It can stop with a law, a pair of indistinguishable alternatives, a budget limit, incompatible readings or failure of the restricted family.

This is bounded autonomy. A person designed the family of possible changes and the measurement interface. The program can discover an unlisted combination inside that family. It cannot guarantee that the family covers reality. The simulated observer has no independent evidence of consciousness.

## 2. The Fibonacci geometry

The native step is T(a,b)=(b,a+b) modulo 9 or, at depth k, modulo 3ᵏ. Its first coordinate after j steps is

**zⱼ = Fⱼ₋₁ a + Fⱼ b**, with F₀=0 and F₁=1.

Use a declared experimental extension. Transition j applies uⱼ T, where each uⱼ is a unit. Number transitions from 1. The observed first mark is

**xⱼ = pⱼ zⱼ**, where **pⱼ = u₁⋯uⱼ** and **p₀=1**.

This follows by induction because scalar multiplication commutes with T. The cumulative products can be chosen independently. Every such choice gives exactly one schedule by uⱼ = pⱼ / pⱼ₋₁ in modular arithmetic.

The geometry of ignorance in this family therefore separates into one set per tick. For each tick keep all units p satisfying pzⱼ=xⱼ. If any set is empty, the evidence and assumptions conflict. Otherwise the number of possible schedules is the product of the set sizes. A change to one cumulative product can alter two adjacent transitions while leaving every other recorded mark intact.

At depth two an ordinary mark coprime to three identifies p uniquely. A 3 or 6 leaves three possibilities for compatible evidence. A zero leaves all six. This explains 3 × 3 × 6 = 54 in the opening example.

The particular pattern of blind ticks comes from Fibonacci. Factorization itself applies more broadly to scalar perturbations of linear laws.

## 3. The cost of testing one's own explanation

Let h be the number of ambiguous product coordinates. Charge one unit for one requested first-coordinate reading at one tick on a reproducible copy. All copies must follow the same unknown schedule. The original record is trusted.

**Exact cost.** For arbitrary unit schedules h additional readings are necessary and sufficient. If an ambiguous tick is never sampled, two worlds can differ only at that product coordinate. Every permitted reading elsewhere agrees. Conversely use a phase whose ordinary mark at the chosen tick is a unit, then divide. At depth two the program rotates the canonical seed (2,5) to make the ordinary mark exactly 1.

**One damaged reply.** If h is positive and at most one additional reply may be arbitrarily wrong, the exact worst-case cost is 2h+1. Ask each unresolved question twice until a disagreement. Ask that one again and use the majority. The only possible error has been spent, so ask subsequent questions once.

For necessity, follow a truthful transcript. Every ambiguous tick needs at least two queries, because an alternative world differing only there can imitate a single reply using its one allowed error. Suppose a strategy always finishes within 2h. Every tick must then get exactly two queries along this path. The last reply can be replaced by the answer from a rival at that tick. The original world can explain this by one error at the last reply. The rival can explain it by at most one error at the earlier reply to that tick. No decision at this budget is guaranteed. If h=0 no further query is needed.

These costs exclude preparing a copy, elapsed ticks and computation. If a whole record is returned for one action the appropriate accounting changes.

## 4. Four witnesses when one cannot be trusted

Suppose we can watch complete simultaneous trajectories starting at consecutive phases of the canonical cycle. All experience the same time-dependent multipliers. At most one entire witness may be unreliable. We no longer require a trusted original record.

**Theorem.** For a horizon of at least four transitions, four predetermined phase witnesses are necessary and sufficient to recover an arbitrary unit schedule at every depth 3ᵏ, k≥1, under this observation rule.

Modulo three the canonical sequence beginning 2,5 reads 2,2,1,0,1,1,2,0 and repeats. Equivalently T⁴ is −I modulo three. Exactly one of every four consecutive ordinary marks is divisible by three. At any tick three of our four witnesses therefore have invertible ordinary marks. Each divides its reported mark by the known ordinary mark. At least two quotients equal the true cumulative product. Take the majority and then successive ratios. Finally check that discrepancies across the entire record involve at most one witness.

For necessity, with only three phase witnesses some tick leaves at least one witness with a nonunit ordinary mark. Choose two cumulative-product sequences differing only at that tick. At k≥2 choose 1 and 1+3ᵏ⁻¹ there. At k=1 choose 1 and 2. The blind witness gives the same mark in both. The remaining two witnesses can be split between the two accounts. The mixed transcript is within one faulty witness of each world. It cannot certify which is true.

More generally a fixed panel tolerating f wholly faulty trajectories needs at least 2f+1 invertible marks at every tick. The same construction proves necessity by splitting at most 2f differing witnesses into two groups. For n phase starts, one residue class of phase modulo four contains at least ⌈n/4⌉ starts. Over four ticks that class becomes blind. Distributing starts evenly attains the best possible minimum n−⌈n/4⌉. Thus the least panel size is **⌈4(2f+1)/3⌉**, allowing distinct copies at repeated phases. This counts access to instruments, not statistical independence. Shared failures beyond the allowance invalidate the guarantee.

## 5. Development evidence

We replayed 81 known seeds against six constant schedules and 24 schedules with one sign change after 2, 4, 6 or 8 transitions. All runs used nine first marks. The 2,430 combinations are a census of that family. They do not estimate real-world frequencies.

| Decision rule | Correct | Wrong | Unresolved |
|---|---:|---:|---:|
| Accept only a unique constant fit | 432 | 72 | 1,926 |
| Admit the 30 schedules and use the passive record | 1,800 | 0 | 630 |
| Same 30 schedules with targeted copies | 2,430 | 0 | 0 |
| Audit all 6⁹ schedules with targeted copies | 2,430 | 0 | 0 |

The restricted investigator required 756 extra single marks overall. It minimizes the worst-case remaining depth recursively within each candidate set. The full investigator required 7,290, averaging three per run. Its larger question space costs more to audit. It represents 10,077,696 schedules through nine small sets.

**Omitted laws.** We changed exactly one transition of a constant schedule to another unit and excluded cases already in the 30-law bank. Across 21,384 seed and schedule combinations the narrow investigator detected incompatibility in 20,184. It returned an incorrect law in the other 1,200. Every one of the broader reconstructions matched. The broader family was designed to include these changes. No general discovery of laws outside that family follows.

**Damage.** We replaced every possible individual reply on clean protected paths by each of the eight other digits, giving 116,640 single-substitution trials. All recovered the true schedule. A separate coefficient program checked the passive counts and all 104,976 four-step seed/schedule combinations. Four-witness tests covered moduli 3, 9, 27 and 81. They included 708,480 column substitutions including unchanged replacements, 4,000 simulated whole-row corruptions and 1,000 selected two-source conflicts. The latter were rejected. Arbitrary two-source failures need not be detectable.

These are deterministic software and mathematical checks. No language model took a new performance test. No sealed CB958 data were used. This study does not qualify the public PenTOME package or establish an advantage over ordinary AI.

## 6. Where autonomy ends

A simulated law can behave exactly as expected in every experiment and change after the horizon. A device might also alter its behaviour in response to the reference seed. Those possibilities defeat the assumption of a common schedule. A failed prediction can indict the model, the measurement or the repeatability assumption. The observer needs a new experiment to distinguish them.

In the thought experiment, the significant act is the deliberate search for a distinction that the current explanation conceals. A witness can recognize that a seemingly decisive fact carries no information about the disputed change. A second witness helps only if its position in the geometry makes it sensitive to that change. Four copies of the same blind view do not supply four different perspectives.

For an AI, the useful question before closure is “Which different explanation would give me exactly this record, and what would make it answer differently?” A practical Navigator should return the assumptions, rival, proposed test, cost, actual reply and stopping reason. If the test cannot be run, preserve the rival. A program's inability to imagine another explanation is never a certificate of completeness.

## 7. Lineage and replication

This extends the PenTOME autonomous investigation profile, ΩLEARNING II, ΩNATIVE VI, ΩINTELLECTUS II, CB656, Geometry XXVI, the knowledge geometry at 5a8e2faa and the agency study at 7eb1fb56. It reuses model revision, distance-based correction and adaptive observation. The contribution here is their specialization to time-varying Fibonacci products, exact costs and phase coverage. No external priority or revision of the uniqueness proof is claimed.

Run bash replay.sh from the archive with Python 3. The controller is in navigator.py, an independent coefficient check in verify.py, the panel decoder in witnesses.py and representative decisions in traces.json. Opening record 53acacc3. Future qualification should withhold the law generator, vary whether copies truly share the law, compare equal-cost generic solvers and score refusals separately from correct answers.
