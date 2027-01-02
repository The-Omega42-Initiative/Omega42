# The Geometry of Consciousness and Agency

*When is it worth changing the experiment? · Ω42 living paper · 2 January 2027*  
Edward Siegfried Campher, direction · ChatGPT, investigation and software · Exploratory

## One question, three courses of action

An observer wants to know which multiplier governs a Fibonacci variant. The starting pair and the change time are uncertain. Each reading shows just the residue of the first mark modulo three. In case A03 ten candidate worlds are listed. Two readings are allowed. One instrument can restart a separate copy from (0,1) under the same law.

Read C, the mark at tick 3 on the original record.

| C | What to do next | What follows |
|---|---|---|
| 0 | Read D, the mark at tick 5 | D of 0, 1 or 2 implies multiplier 5, 2 or 4 respectively |
| 1 | Stop | The multiplier is 1 |
| 2 | Use E, tick 1 of the controlled copy | E of 1 implies 4, E of 2 implies 8 |

Every branch is verified for this table. No passive two-look strategy works throughout it. The observer can avoid intervention on two of the three possible branches. This is a distinction between needing a capability available and needing to exercise it at every opportunity. The number of branches says nothing about their probability.

## What makes an action informative?

In the native world T(a,b)=(b,a+b) modulo 9, observation timing alone can make a difference. For example, the pairs (2,1), (2,4), (2,7) cannot be separated by first marks at multiples of four. One additional reading at tick 1 separates them. That choice changes the record while leaving the trajectory intact.

For law identification, explicitly allow the family uT with an unknown unit u. Consider distinguishing u=1 from u=4 when both coordinates are multiples of three. Every homogeneous linear operation on the pair preserves this set. The two multipliers act identically on it. Even a controller choosing operations from the entire past record makes identical choices in the two worlds, by induction from equal starting states and equal observations. Waiting, combining and redirecting these states cannot settle this question.

A known reference changes the result. If b is known, add r to b before the first step. The new first mark is u(b+r). With exact full-depth observation modulo 3ᵏ this identifies all units uniquely exactly when b+r is a unit. If it is a unit, divide by it. Otherwise for k≥2 the two units 1 and 1+3ᵏ⁻¹ give the same mark. For k=1 a nonunit is zero. At the seed (3,0), r=1 reveals u in one look.

A controller restricted to the multiples-of-three subsystem must explain where that reference comes from. In a larger model another subsystem could supply it through a specified coupling. A reset, a reliable copy and a full-resolution reading are different permissions. The pilot's E has only ternary resolution, so its first mark cannot generally distinguish 1 from 4.

## The missing world

Return to A03. The admissible tuple (4,6,1,6) and the omitted tuple (1,0,4,4) have the same five readings, 2 0 1 0 1. Entries in a tuple are the two seed coordinates, the initial multiplier and the switch tick. The targets differ. Adding that one possibility invalidates the guarantee, even with all five readings. A smaller table is justified only by valid prior constraints. The pilot explicitly stipulated its tables.

The executable guard can inspect an expanded table for such a pair. It cannot establish that an AI has listed every real possibility. This remains a modelling judgement. Missing information about the candidate space should be carried into the answer as a condition.

## Philosophical interpretation

A limited form of agency is visible in the branching rule. A difference in an observer's memory changes its next action. The action can determine which future distinctions become accessible. An observer can also preserve the option to intervene while leaving the system undisturbed when the question is already settled.

This gives a precise question for an embodied observer. Can the same Fibonacci dynamics produce the memory, selector and reference needed to carry out that policy internally? Here the selector is an external program. Treating it as a conscious subject or asserting free will would add premises. A constructive next test is to specify the controller's state, reference source, reversible coupling and readout, then compare joint trajectories under equal resources.

This work extends CB473, the December Agency I–IV studies and the 2 January knowledge geometry. It adds no selection axiom.

## A reversible reference inside an enlarged system

We took a first step toward that controller. Add a reference pair (p,q) starting at the canonical seed (2,5), a memory digit m initially zero, and a retained choice bit h. Couple the reference by replacing b with b+hq. Apply uT to the target and T to the reference. Add the resulting target first mark x to memory modulo 9. The joint output is

(x,y,q,r,m′) = (u(b+hq), u(a+b+hq), q, p+q, m+x) modulo 9.

For a fixed law and retained choice, the inverse recovers a=(y−x)/u, b=x/u−hq, p=r−q and m=m′−x. This proves reversibility for each actual law. It does not give an uninformed observer a free inverse.

At (3,0), no coupling leaves memory zero for all six units. With coupling, memory reads 5,1,2,7,8,4 for units 1,2,4,5,7,8. Multiplication by 2 modulo 9 recovers the unit. With known b, skip coupling when b is a unit and couple otherwise. Each choice uses the same reference and register. The rule requires b to be known and the choice retained. If the memory is read only modulo 3, the full distinction is lost again.

The reference evolves inside the enlarged model. We introduced the coupling, register, timing and selector as experimental resources. Their emergence from the lone native step remains open. This one-step experiment concerns initial multiplier identification. It does not implement the complete two-query policy inside a single Ω42 orbit.

## Scientific Appendix · Does an ordinary AI choose better?

The opening record 5a1e1070 set the scoring plan. Two fresh twelve-question blocks each went to three separate same-model sessions with no inherited conversation. The ordinary session could choose a method. The guidance session got a short instruction to separate rivals. The planner session received that instruction plus access to an executable exact solver. One assigned packet read was allowed, plus one planner call for that arm. Separation was by instruction in a shared workspace. Each session returned only a class and first move. No participant had to construct the table from free text.

| Condition | A | B | Class and valid first move | Class alone |
|---|---:|---:|---:|---:|
| Ordinary | 12 | 9 | 21/24 | 22/24 |
| Written guidance | 10 | 6 | 16/24 | 18/24 |
| Guidance and planner | 12 | 12 | 24/24 | 24/24 |

The three additional successes over ordinary were all in B. In B04 ordinary selected the correct first column but wrongly promised passive success. In B05 it missed a valid intervention. In B07 it selected a losing first column despite correctly recognizing passive solvability. The primary difference was 12.5 percentage points. Written guidance scored lower in both blocks. There were only two sessions per condition. Items within a packet share a session and all participants used the same model family. These figures do not establish a population effect, an improvement in the model itself, or a general PenTOME advantage. We did not measure effort or speed. The planner supplies the decision directly. The incremental benefit observed is a property of that combined workflow, and another correct finite search could provide the same service.

### Design and independent checks

Seeds range over all 81 pairs, u over six units, c over 2,4,6,8,10. Tick 10 means no change in the observed window. Each row samples 9 to 13 distinct descriptions. Targets encode u, c/2 or an exact first mark. A–D report four distinct first marks reduced modulo three. E reads a controlled copy at another specified time, also modulo three. Each packet contains four passive guarantees, four requiring access to E and four with no guarantee in two readings. The generator used the planner to balance the bank and exclude one-shot solutions and cases with over two winning first moves. The data are selected test problems. Their frequencies have no claim to represent practice.

A separate scorer reconstructed observations from Fibonacci coefficients and enumerated every first move and response-dependent second move until finding a solution or exhausting possibilities. It agreed with the planner on all 24 classes and all winning first moves. The planner's branches were checked for every candidate. The test measures choosing a strategy. It did not require participants to execute the later branches.

As a separate post-test sensitivity analysis we removed the restrictions on admissible worlds. All 24 expanded tasks included at least two histories with identical available observations and different target values. All 16 original guarantees then disappeared. This changes the premise. It is a warning about unverified candidate lists, not an error in the original conditional answers.

The reversible reference passed 708,588 inverse checks and 486 known-seed decisions. These are exact program checks, separate from the six sessions.

### Replay

In this directory run bash replay.sh with Python 3. Keep a copy if you wish to preserve original generated packets before replay. The generator uses fixed seeds. The six reply files are transcriptions of participant final lines, including identical returns for a0 and a2. The order is ordinary, guidance, planner for A and planner, ordinary, guidance for B. check.py prints exact decisions, correct classes, false guarantees on N and false N on solvable cases. proofs.json contains decision trees. guard.py checks an expanded candidate list. relay.py tests the joint map. No held-out CB958 questions were consulted.

For adoption, expose the conditional decision tree and the assumptions about missing candidates. Request a physical or empirical check of those assumptions where appropriate. Compare with a generic solver and a matched tool budget on unseen cases before any public performance claim.
