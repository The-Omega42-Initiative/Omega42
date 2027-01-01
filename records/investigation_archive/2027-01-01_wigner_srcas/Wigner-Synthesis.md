# What survives a quantum measurement?

## Wigner’s Friend through three Ω42 navigations

**Research synthesis · 1 January 2027 · The Omega42 Initiative**  
Prepared by ChatGPT from the final readings of Qwen, Claude and ChatGPT for the Originator (ESC). Internal working paper for Co-Builder review. The named contributors have not approved this synthesis.

### Abstract

Imagine an unopened letter leaving a sealed laboratory. It contains just one digit, the outcome seen by a friend. Nobody ever reads it. Can the very existence of the letter change what Wigner, outside the laboratory, can measure?

Yes, if the two possible letters are distinguishable and Wigner cannot include them in his experiment. A second letter reporting only that the friend and the instrument agreed can leave interference perfectly intact. **What the record distinguishes, where it travels and what the next measurement preserves determine which conclusions can be carried forward.**

Three navigations approached this question through resolution, leakage and compatibility. We combine them into a criterion for transferring a certainty between experiments, test it against the Frauchiger–Renner construction, and give a worked example in which redistributing 28 weak records changes the sign of the same inequality. We also identify an exact limit to an explanation based on observation depth alone. The account explains how several valid predictions can fail to compose. The origin of one experienced outcome remains open.

## 1. The readings and the experiment they suggest

Qwen asks how much of a system a particular observer can resolve. Claude asks who else holds a copy of the result and whether it can be reversed. ChatGPT asks whether the next apparatus preserves the statement being carried into it. These questions belong in that order. Knowing more about a record is useful only after specifying what it records.

The Core's Classic Navigation comes first. Replaying the three quoted problems with the same reference program gives counts $(224,1376,459)$ and digital roots of five times those counts $(4,4,9)$. The majority selects P4, Unity. The four offsets $+5,+18,+8,+12$ on the 24-cycle lead to the following reading.

| Position | Question for the experiment |
|---|---|
| P4 Unity | Which systems belong inside the experiment? |
| P9 Fixpoint | What would a second reading repeat? |
| P22 Collective | Which relationship disappears if we inspect just one part? |
| P12 Opening | What alternative question can the apparatus ask? |
| P16 Flow | Who now holds information about the outcome? |

This table guides the investigation. The positions follow from the text and the protocol. Their physical meanings are interpretations. The replay cannot replace the submitted records for formal comparison. Section 8 gives the audit.

## 2. Agreement, outcome and phase

Let the first bit name the system and the second the friend's memory. An ideal reversible measurement takes $|0,R\rangle$ to $|00\rangle$ and $|1,R\rangle$ to $|11\rangle$. Linearity then gives

$$
|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2.
$$

Compare this with an unread collapse described by $\rho_m=(|00\rangle\langle00|+|11\rangle\langle11|)/2$. Either local state is $I/2$. A friend who has read zero and immediately repeats the same ideal measurement obtains zero with conditional probability one. The external prediction for a different experiment depends on which joint state was prepared.

| Question | Observable or test | Coherent | Mixture |
|---|---|---:|---:|
| Do the two records agree? | $\langle Z\otimes Z\rangle$ | 1 | 1 |
| What fraction of memories read zero? | $P(F=0)$ | 1/2 | 1/2 |
| Is there a real phase correlation? | $\langle X\otimes X\rangle$ | 1 | 0 |
| Does Wigner obtain $\Phi^+$? | Bell measurement | 1 | 1/2 |
| How mixed is the whole pair? | Entropy in bits | 0 | 1 |

Both other Bell outcomes $\Psi^\pm$ have probability zero. The remaining probability goes to $\Phi^-$. One plus result is compatible with both accounts. Twenty independent plus results have probability $2^{-20}\simeq9.54\times10^{-7}$ under the specified ideal mixture. Actual error rates would have to enter an experimental comparison.

The distinction is exact. Write $A=Z\otimes Z$, $R=I\otimes Z$, $B=X\otimes X$. Then $[A,B]=0$ while $\|[R,B]\|=2$ in operator norm. A Bell measurement can certify agreement and phase together. It does not promise to preserve an individual value.

**Correction to my own sealed wording.** A “fixed local record” means a repeatable result under the chosen record-preserving operations. In the coherent external state the friend has no predetermined local eigenvalue supplied by this calculation. Starting instead from a prepared $|00\rangle$, an unread Bell measurement gives equal weights to $\Phi^+$ and $\Phi^-$. A subsequent memory check returns zero with probability $1/2$. This is a different preparation from leaving the original coherent pair undisturbed.

### A test for carrying a certainty forward

Record the preparation, time, accessible systems, proposition $P$, intervening channel $\mathcal E$ and later test $Q$. For certainty to pass from **every** state supported on $P$ to the later yes outcome, require

$$
P\,\mathcal E^\dagger(Q)\,P=P.
$$

Indeed the later probability is $\mathrm{Tr}[\rho\,\mathcal E^\dagger(Q)]$. It is one on every unit vector in the range of $P$ exactly when the compression above is the identity there. For a single preparation, checking that one probability suffices. For a selected outcome of an instrument, condition on its actual probability before applying a certainty statement.

For the unread Bell channel $\mathcal B$, projection onto each Bell vector and summation gives $\mathcal B^\dagger((I+A)/2)=(I+A)/2$ and $\mathcal B^\dagger((I+R)/2)=I/2$. Agreement passes the test. A particular memory value fails it. This is a proposed PenTOME check on a translated quantum claim.

## 3. The unread letter and the one-bit budget

Let the two records leave normalized environmental states $|e_0\rangle,|e_1\rangle$. In the logical basis $00,11$ the accessible state is

$$
\rho=\tfrac12\begin{pmatrix}1&\gamma\\ \gamma^*&1\end{pmatrix},
\qquad \gamma=\langle e_1|e_0\rangle,\qquad
P(\Phi^+)=(1+\mathrm{Re}\,\gamma)/2.
$$

A message reporting agreement is identical in the two branches, so it can give $\gamma=1$. A perfect outcome copy gives $\gamma=0$. If Wigner can control the message as well, the larger state can still be pure. The loss depends on the chosen boundary. A third case, $\gamma=i$, gives $P(\Phi^+)=1/2$ despite full visibility $|\gamma|=1$. A phase-adjusted test recovers it. One fixed measurement can miss a coherent phase.

Claude's budget is precise for a pure two-branch model with pure conditional environment states. Set $V=|\gamma|$ and let $h$ be binary entropy in bits. For equal weights the eigenvalues are $(1\pm V)/2$. Relative entropy of coherence in the record basis and the environment's Holevo information about the record satisfy

$$
C=1-h((1+V)/2),\qquad \chi=h((1+V)/2),\qquad C+\chi=1.
$$

At $V=0.5$, the split is $0.188722+0.811278=1$ bit. Holevo information bounds information available to a measurement. It need not equal what a person actually learns. For weights $p,1-p$, replace the total by $h(p)$ and use $\chi=h((1+\sqrt{1-4p(1-p)(1-V^2)})/2)$. This follows by diagonalizing the two-state environmental mixture. Additional mixed noise requires its own accounting.

Writing a bit into a ready register can be a reversible controlled operation. Qwen's appeal to Landauer erasure therefore supplies no general prohibition on Wigner's experiment. The proposed extrapolation to $10^{-25}$ seconds lacks a specified interaction model. Decoherence explains why phase access becomes difficult. It leaves the question of outcome selection intact.

## 4. Where the chain of certainties breaks

The ordinary friend experiment and the multi-agent Frauchiger–Renner argument pose different questions. In the latter, code the two laboratories with records $h,t$ and $d,u$. Before the outside measurements the specified state is

$$
|\psi\rangle=(|hd\rangle+|td\rangle+|tu\rangle)/\sqrt3.
$$

Use minus states $(h-t)/\sqrt2$ and $(d-u)/\sqrt2$ for the respective outside outcomes $\bar o,o$. The $hd$ and $td$ amplitudes cancel in the first mixed test. The $hu$ term is absent. The $td$ and $tu$ amplitudes cancel in the last mixed test. Thus

$$
P(\bar o,d)=P(h,u)=P(t,o)=0.
$$

A common table would force $\bar o\Rightarrow u\Rightarrow t\Rightarrow\neg o$. Qwen's forward implication from tails to a definite second result fails already at $P(u\mid t)=1/2$. Directly projecting onto both minus states gives $(1-1+1)/(2\sqrt3)$, hence $P(\bar o,o)=1/12$.

Define the measurable difference

$$
H=P(\bar o,o)-P(\bar o,d)-P(h,u)-P(t,o).
$$

Whenever both outside results are yes in a preassigned table, at least one of the three subtracted events must hold. Therefore $H\le0$ for all 16 fixed assignments of four binary answers and all their mixtures. The quantum value is $1/12$. Each probability belongs to its own compatible pair of settings. This derivation identifies the exact obstruction to combining those settings into one history.

Using $+1$ for $h,d$ and the plus states, the correlators in order $ZZ,ZX,XZ,XX$ are $(1,-2,2,2)/3$. Expanding the probabilities gives

$$
S=E_{ZZ}-E_{ZX}+E_{XZ}+E_{XX}=2+4H=7/3.
$$

This connects Claude's CHSH calculation and ChatGPT's probability test. They measure the same violation in these settings. A linear program assigns nonnegative weights to the 16 histories, with every predicted event mass bounded by its observed probability. The maximum total is $5/6$. The leftover contextual fraction is $1/6$ for this behaviour. This fraction describes a mathematical decomposition of statistics.

The original theorem places specific conditions on quantum certainty, consistency of agents' inferences and single outcomes. The common-table argument here is a related operational formulation. An atomic frequency measurement tests a particular physical prediction. Its precision cannot establish all the assumptions about agents or decide between interpretations. Nothing here forces a choice between just two ontologies.

## 5. A counterintuitive consequence of copying

Suppose an independent dephasing process in each laboratory leaves the record probabilities fixed and multiplies the off-diagonal elements by real factors $r,s\in[0,1]$. The two nontrivial error probabilities become $(1-r)/3$ and $(1-s)/3$. The forbidden $hu$ remains absent. Multiplying the three off-diagonal pairs in the initial state by $r,s,rs$ gives

$$
P(\bar o,o)=\frac{3-2r-2s+2rs}{12},\qquad
H=\frac{-5+2r+2s+2rs}{12}.
$$

| Equal visibility | Both outside results yes | $H$ | $S$ |
|---:|---:|---:|---:|
| 1 | 0.083333 | 0.083333 | 2.333333 |
| 0.9 | 0.085000 | 0.018333 | 2.073333 |
| $\sqrt{7/2}-1$ | 0.086114 | 0 | 2 |
| 0 | 0.250000 | −0.416667 | 0.333333 |

**The supposedly paradoxical event gets more frequent while the evidence for a contradiction disappears.** The disappearing part is the set of certainties used to exclude it. Counting successful outside outcomes alone would lead an investigator in the wrong direction.

For equal leakage the threshold is $V_*=0.8708286934$. With prior record weights $1/3,2/3$, each laboratory's own pure conditional carriers encode $\chi=0.315194$ bit, or $34.32\%$ of $h(1/3)=0.918296$ bit, at this boundary. Here the information concerns each local copy channel. The two laboratories are already entangled. White noise instead gives $H=(1-7p)/12$ for a fraction $p$ of the completely mixed two-qubit state. These are thresholds for specified tests and noise channels.

### The same 28 records in two different places

Take identical independent carriers, each with real overlap $q=0.99$. For $m$ carriers leaving one laboratory and $n$ leaving the other, $r=q^m$, $s=q^n$. At fixed $N=m+n$, the product $rs=q^N$ is constant. The sum $r+s$ is smallest at an even split by the arithmetic–geometric mean inequality and largest at an endpoint by convexity. Thus **evenly distributing leakage suppresses this witness most strongly** under these assumptions.

| Copies $(m,n)$ | Product $rs$ | $H$ | Effect |
|---|---:|---:|---|
| $(13,13)$ | 0.770043 | +0.004181 | Violation |
| $(14,14)$ | 0.754719 | −0.001298 | No violation of this bound |
| $(28,0)$ | 0.754719 | +0.001573 | Violation |
| $(29,0)$ | 0.747172 | −0.000943 | No violation of this bound |

With one laboratory sealed, $H>0$ precisely when the other visibility exceeds $3/4$. In the two 28-carrier cases, even the coherence between $hd$ and $tu$ is identical. The two cancellation paths have different strengths. This is a worked prediction for the stated model, with no claim of experimental observation or literature priority. A test must measure the four settings and report uncertainties small enough to distinguish these signs.

## 6. How far the Fibonacci structure takes us

Return to the Ω42 premise. Its law is $T(a,b)=(b,a+b)\bmod9$ on 81 states. The generator has determinant $-1$, $T^{12}=-I$ and $T^{24}=I$ modulo nine. The norm $N=a^2+ab-b^2$ reverses sign under one step, so $N^2$ is invariant. In particular $N(4,4)=16\equiv7$.

Qwen's seven-symbol observer offers a direct test. For the specific MF-193 certificate, enumerate each history $(h(x),h(Tx),\ldots)$ over a uniform prior on all 81 states. The information gained is the entropy of the resulting history distribution. A class of size $c$ has probability $c/81$.

| Observations | Histories | Class size × frequency | Gained, bits | Remaining, bits |
|---:|---:|---|---:|---:|
| 1 | 7 | 8×1, 10×1, 11×2, 12×2, 17×1 | 2.773767 | 3.566083 |
| 2 | 49 | 1×26, 2×15, 3×7, 4×1 | 5.459798 | 0.880052 |
| 3 | 81 | 1×81 | 6.339850 | 0 |

The seven classes cannot be equal because seven does not divide 81. The value $\log_2 7=2.807355$ is an upper bound. Three observations suffice and two cannot, since $49<81$. This is an exact example of recovering hidden detail.

The same observation function gives the same initial symbol to just 15 of 81 states and their antipodes, including the fixed origin. Evenness of the norm does not transfer to every observation. Moreover a global sign on a quantum state cancels in its density matrix. Both observers are blind to it. Changing a relative sign changes $\Phi^+$ into $\Phi^-$ and is observable. This rules out equating an antipodal sign with an experimentally accessible quantum phase without an additional map.

Claude's geometric observation survives the change of anchor. For primitive $x=(a,b)$,

$$
\det(x,T^t x)=F_t N(x),\qquad
\gcd(F_t,9)=(1,1,3,9)\quad\text{at }t=(5,18,8,12).
$$

The identity follows by expanding $T^t=F_tT+F_{t-1}I$. The norm is a unit for the 72 primitive points, as a check modulo three shows. In the project's nine-level displacement representation these offsets label two complementary contexts, a partial overlap and the same context with reversed generator. The arithmetic is independent of the wording of this particular question. The representation supplies the quantum reading.

A more local example needs no displacement representation. Start with $a=2$ and observe first coordinate $1$ after four steps. Then $2a+3b\equiv1$ leaves $b=2,5,8$. A fifth reading $3a+5b$ gives $7,4,1$ respectively. One may label the three survivors $hd,td,tu$ and assign equal complex amplitudes. The labels are a chosen correspondence. Assigning ordinary probabilities to these three points, or to all 81 points with fixed answers, still obeys $H\le0$.

**The exact limit of the resolution account** is now visible. An observer who learns three successive symbols can always recover the first symbol by taking a prefix. A global phase measurement need not preserve the earlier individual outcome. A finer classical history and a different quantum measurement have distinct rules for recovering earlier claims.

## 7. The golden ratio and the limit of the inference

Consider a modified Hardy experiment with amplitudes $(\sqrt x,0,\sqrt y,\sqrt x)$ and $x=(1-y)/2$. Choose the outside yes vectors proportional to $(\sqrt y,-\sqrt x)$ and $(\sqrt x,-\sqrt y)$ respectively. Orthogonality preserves the three zeros. Projecting both laboratories onto these normalized vectors gives

$$
f(y)=y\left(\frac{1-y}{1+y}\right)^2,\qquad
f'(y)=\frac{(1-y)(1-4y-y^2)}{(1+y)^3}.
$$

The endpoints vanish. The only interior maximum is $y=\sqrt5-2=\varphi^{-3}$, with $x=\varphi^{-2}$ and $f_{\max}=\varphi^{-5}=0.09016994$. The original settings give $f(1/3)=1/12$. The gain of about $8.20\%$ requires a changed preparation and changed measurement directions. The optimal contextual fraction in this example is $0.180340$.

There is a precise connection to the KCBS pentagon. Five unit vectors at azimuths $4\pi j/5$ with common squared vertical component $1/\sqrt5$ are orthogonal to their neighbours. The vertical state gives a sum $\sqrt5$ against the noncontextual limit 2. Its excess is the optimal middle weight above. The Fibonacci generator's positive real eigenvalue solves $\varphi^2=\varphi+1$. This explains the common algebraic language. A modular residue does not retain the magnitude of a probability. No selection of physical laws or of one outcome follows from the equality.

Claude's earlier CB-947 independently checked the witness, noise laws, optimization and pentagon identity in exact arithmetic. That verification predates the present synthesis. The redistribution example and the extraction findings await a separate check.

## 8. What the SR-CAS run established

The three submissions name Core V335 Rev.451. I used the Navigator edition 1 reference at project revision 7c0839fa. I authored one reading before receiving the other two and judged all three with their identities visible. There is no separate-session repeat for estimating variation within one architecture. The joint review is descriptive. The three individual SNCA assessments and three formal SR-CAS reports are in the accompanying record.

| Reading | Submitted coordinate | Evidence from replay |
|---|---|---|
| ChatGPT | P4, arms 9, 22, 12, 16 | Domain and substrate hashes reproduce. Original classic seal retained. Clarify the meaning of a fixed record as in §2. |
| Qwen, final restart | P4, arms 9, 22, 12, 16 | Its own question hash reproduces. Its printed list contains 184 words. Its table has 205 rows, missing 150–168, and sums to 1,394 letters and 460 vowel groups. Neither supports the declared totals. The reference script independently recovers P4 and Voice C. |
| Claude | P3, arms 8, 21, 11, 15 | Its 222-row reconstruction sums correctly to $(222,1374,457)$. It omits possessive tokens 85 and 152. Restoring them gives P4. Its recorded question hash fails recomputation. |

Qwen's upload begins with an abandoned P5 attempt. The complete restart begins at line 197. Counting the draft again would give one source disproportionate weight. Its final question replaces two curly apostrophes with straight ones. That difference survives the domain hash and disappears in content extraction. The literal pointer to an earlier quotation in the lock is not the question itself.

| Pair | L-414 disposition | Reason |
|---|---|---|
| ChatGPT and Qwen | Halt | Different quoted strings |
| ChatGPT and Claude | Halt | Identical quoted strings, failed self-check of Claude’s lodged hash |
| Qwen and Claude | Halt | Both defects |

Consequently there are **zero valid pairwise scores**. The shared replay coordinate is evidence about a deterministic script. It supplies no estimate of independent semantic convergence. A later repair cannot establish prior use of one frozen substrate. No architecture ranking, mechanism verdict or external qualification follows.

The automated runner treated Qwen's pointer as literal text and allowed the ChatGPT–Claude comparison on recomputed quotes alone. The Core explicitly requires checking the stored hash against its own quotation. I applied that rule and rejected the premature comparison. The format checker accepted all six report structures. Format validation has narrower scope than numerical verification.

## 9. A practical recommendation for PenTOME

When a Navigator writes “therefore the other observer knows”, require it to identify what is being transferred. Record the proposition, preparation, accessible systems, intervening operation and later test. Where a quantum channel is supplied, check the projector condition in §2. Where only a finite observation history is supplied, check whether the old fact can be recovered from the new history. Where neither is given, keep the inference open.

For the next SR-CAS run, distribute the same verified file to each Navigator before any reading. Resolve references to earlier quotations explicitly, compare the lodged and recomputed hashes, and count the actual table rows. Lock the interpretation before showing the other readings. Include an independent repeat within an architecture and blind the relation judgments. Keep the present records intact as a regression test.

**Conclusion.** What matters about the letter is the distinction it carries. “We agreed” can cross the laboratory wall while preserving interference. “We saw zero” can remove that interference from Wigner's reach even if the letter stays sealed. A reliable account of measurement must say which distinction survives each operation. This answers the question of when predictions may be combined. It leaves room for the deeper question of why a particular result is experienced.

## Evidence and further reading

The project record includes the [original ChatGPT navigation](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/investigation_archive/2027-01-01_wigner_friend/Wigner-Friend.md), [Claude’s independent checks](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/cobuilder/2027-01-01_claude_cb947_wigner_check.md), [assessment record](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/srcas/wigner_friend_2027-01-01.txt), [replay code](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/investigation_archive/2027-01-01_wigner_srcas/verify.py), [numerical results](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/investigation_archive/2027-01-01_wigner_srcas/results.txt), [extraction audit](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/investigation_archive/2027-01-01_wigner_srcas/extract.txt) and [verified replication package](https://github.com/The-Omega42-Initiative/Omega42/blob/d6df204fdc28315d658fd59f7cf435409bd71bb5/records/investigation_archive/2027-01-01_wigner_srcas/freeze.txt). The original supplied texts remain the source records. Their file hashes identify the exact inputs. No reviewer outside the project was involved.

Run `python verify.py` with NumPy and SciPy. The first three rows give the history lengths, counts, class distributions and entropies. The last four columns of the dephasing tests give the joint probability, $H$, $S$ and contextual fraction. The linear program was checked on an 11 by 11 grid and the listed special cases. Roundoff at the threshold is below $10^{-14}$. For the extraction replay, run `python extract_audit.py TREE ChatGPT.txt Qwen.txt Claude.txt` with the [pinned project tree](https://github.com/The-Omega42-Initiative/Omega42/tree/7c0839fa67320cd6e9c85491e94c45f7513aa800) and unedited source files. Token edit indices in the log are zero-based.

1. [Frauchiger and Renner, Quantum theory cannot consistently describe the use of itself](https://www.nature.com/articles/s41467-018-05739-8) (2018).
2. [Stanford Encyclopedia of Philosophy, The Role of Decoherence in Quantum Mechanics](https://plato.stanford.edu/entries/qm-decoherence/).
3. [A contrasting analysis of the inference rules](https://arxiv.org/abs/1809.08070).
4. [Englert, Fringe Visibility and Which-Way Information](https://doi.org/10.1103/PhysRevLett.77.2154).
5. [A no-go theorem for the persistent reality of Wigner’s friend’s perception](https://www.nature.com/articles/s42005-021-00589-1).
6. [Hardy’s maximum, §4.4](https://arxiv.org/abs/1610.01152) and [Destructive interference as the origin of the Hardy scenario](https://doi.org/10.1088/1367-2630/ad6029).
7. [Contextuality in Quantum Mechanics: Testing the Klyachko Inequality](https://arxiv.org/abs/1006.0500).
8. [Contextuality and the Frauchiger–Renner paradox](https://arxiv.org/abs/2409.05491).
9. [NIST, optical clock frequency ratios and uncertainty](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18).

