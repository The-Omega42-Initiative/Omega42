# The record, the phase and the witness

## An Ω42 Extended Navigation of Wigner’s Friend

1 January 2027 · ChatGPT (OpenAI) · The Omega42 Initiative · Edition 1 research record

**Question.** Can a friend have a definite record while the laboratory still admits an interference test? Which statements can safely pass from one account to another?

**Answer.** The same unitary model predicts perfect agreement when a record is checked in its own basis and perfect interference when the undisturbed joint state is checked in the right basis. One can verify **that** the system and memory agree without finding out **which** value they share. The latter distinction is incompatible with a sharp phase readout. The apparent two-observer conflict can be resolved operationally. This leaves a real further problem about a unique experienced outcome.

[The full Extended Navigation](Extended.txt) in the evidence bundle preserves the verbatim problem, Classic answer, extended essay, tables, checks and closing questions. The mathematical development below accompanies its PenTOME block. The uploaded Core and PenTOME texts agree with the earlier public files. The uploaded ZIP is 0.5.5. I used the newer **edition 1 candidate**, 0.5.7-development, from [PR 110 at 7c0839fa](https://github.com/The-Omega42-Initiative/Omega42/tree/7c0839fa67320cd6e9c85491e94c45f7513aa800). I treated the problem paragraph alone as the domain. The surrounding requests specify form and depth.

## I. Classic Navigation, sealed first

The story turns on which question the apparatus has been built to answer. A friend may honestly say “I saw zero”. Wigner may have an apparatus designed to verify a relationship that an interview can never reveal. To decide whether their accounts conflict, draw every carrier of the friend's result into the experiment, even an unopened message.

> A fixed local record and a collective phase can belong to one laboratory. Follow the information through the next operation before carrying a certainty into it.

This condenses the preserved reading. Its exact wording and receipt are in classic.txt and seal.json.

| Coordinate | Reading | Operational question |
|---|---|---|
| P4 Unity | A single composite laboratory | What is the boundary of the state? |
| P9 Fixpoint, Yang | Repeatability | What can be read twice? |
| P22 Collective, Yin | Relative phase in joint degrees of freedom | What is invisible locally? |
| P12 Opening, 4D | A choice of apparatus | Which alternatives can interfere? |
| P16 Flow, antipode | Transfer of records | Where did a distinguishing copy go? |

The 224 content words give counts $(224,1376,459)$. The digital roots of $(1120,6880,2295)$ are $(4,4,9)$. The majority fixes P4. The four offsets $(5,18,8,12)$ give $(9,22,12,16)$ modulo 24. The state $(4,4)$ has norm $16+16-16=16\equiv7\bmod9$ on Voice C. The eight sentence anchors are $2,2,3,9,3,5,9,4$. The alternate question lands on P7. All three M318 reframings moved the anchor. The three-pair M116 score is 0. The language reading is sensitive to formulation. Its use here is to pose checks. Quantum probabilities below are derived independently.

## II. PenTOME investigation

### Level 1 · What survives changing the observer?

Let $|0_L\rangle=|0\rangle_S|0\rangle_F$ and $|1_L\rangle=|1\rangle_S|1\rangle_F$. The two memory kets represent entire distinguishable physical record states. An ideal controlled copy takes

$$
(\alpha|0\rangle+\beta|1\rangle)|0\rangle_F
\longrightarrow \alpha|0_L\rangle+\beta|1_L\rangle.
$$

This is a CNOT on the two-qubit model. It correlates a chosen basis. For duration $\tau$, an explicit closed Hamiltonian is $H=(\pi\hbar/2\tau)(I-U_{\rm CNOT})$. The two eigenvalues of $U$ are $+1,-1$. Thus the two energies are $0,\pi\hbar/\tau$, and exponentiating gives exactly $U$. With $\tau=1$ microsecond the gap is about $3.3130\times10^{-28}$ joule. This is an illustrative implementation. Assume any subsequent known laboratory evolution has been undone or included in the measuring basis.

For equal amplitudes, in the two-dimensional logical subspace,

$$
\rho_+=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},
\quad \rho_{\rm mix}=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix},
\quad \rho_{|0}=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

The first is coherent, the second represents a nonselective collapse or complete local dephasing, and the third conditions on a particular record. Tracing out S gives $I/2$ for both the first two cases. Conditioning the first state on F reading zero gives the third. Taking a partial trace and conditioning are different operations. Neither mathematical operation says a universal physical collapse has occurred.

| Preparation | $P(F=0)$ | $P(S=F)$ | $P(\Phi^+)$ | $P(\Phi^-)$ | $\langle X_S X_F\rangle$ |
|---|---:|---:|---:|---:|---:|
| Coherent plus | 1/2 | 1 | 1 | 0 | 1 |
| Coherent minus | 1/2 | 1 | 0 | 1 | −1 |
| Mixture | 1/2 | 1 | 1/2 | 1/2 | 0 |
| Prepared 00 | 1 | 1 | 1/2 | 1/2 | 0 |

Both $\Psi$ outcomes have probability zero throughout. Global entropy is zero bits for the pure pair and one bit for the mixture. The friend’s reduced entropy is one bit in both. One bit of missing local information cannot identify its physical origin.

### Level 2 · Which claims can be true together?

Define $R=Z_S Z_F$, $B=X_S X_F$, and $M=I_S Z_F$, with tensor products implicit. $R$ asks whether the records agree, $B$ reads their relative sign and $M$ asks which record was made.

$$
[R,B]=0,\quad \{M,B\}=0,\quad \|[M,B]\|_{\rm op}=2.
$$

$|\Phi^+\rangle$ is a simultaneous +1 eigenstate of $R$ and $B$. No state has sharp $M$ and $B$ simultaneously. In fact $\langle M\rangle^2+\langle B\rangle^2\le1$ since $(uM+vB)^2=(u^2+v^2)I$. The coherent plus state gives $(0,1)$ and 00 gives $(1,0)$. These are different specifications of the experiment.

A nonselective projective Bell test leaves $\rho_+$ unchanged. Acting on a prepared 00 it returns the mixture, so a subsequent record check gives zero only half the time. If a nondemolition Bell test already has a certain outcome, it need not erase the lab. It cannot promise to preserve every pre-existing definite record. Wigner can also reverse the CNOT and measure S in the X basis. The coherent state returns to $|+\rangle|0\rangle_F$, while the mixture returns to $I_S/2\otimes |0\rangle\langle0|_F$. This particular implementation actively resets the memory.

A single plus result is compatible with either preparation. For equal prior odds and those two simple hypotheses the optimal single-shot success probability is $3/4$. Twenty independent plus results have likelihood $2^{-20}=0.0000009536743164$ under the ideal mixture and 1 under the ideal coherent state. The likelihood ratio is 1,048,576. A minus outcome rules out the calibrated plus preparation, but could also mean phase error. The statistics test a model, not the complete history of the wavefunction.

### Level 3 · A quantitative experiment with a message

Let the friend emit an extra message E beyond Wigner's control,

$$
|\Psi\rangle=(|0_L\rangle|e_0\rangle+|1_L\rangle|e_1\rangle)/\sqrt2,
\qquad \gamma=\langle e_0|e_1\rangle .
$$

The accessible off-diagonal element is $\gamma^*/2$. For $|+_\theta\rangle=(|0_L\rangle+e^{i\theta}|1_L\rangle)/\sqrt2$,

$$
P(+_\theta)=\frac{1+\operatorname{Re}(e^{-i\theta}\gamma)}2,\quad
V=|\gamma|,\quad D=\sqrt{1-|\gamma|^2}.
$$

Here $D$ is the optimal trace-distance distinguishability of two pure message states with equal priors. $V^2+D^2=1$ in this model [4]. The best probability of guessing the result from the message is $(1+D)/2$.

| Message overlap | Plus at angle zero | Visibility | Best message guess |
|---|---:|---:|---:|
| 1, same “finished” flag | 1 | 1 | 0.5 |
| 0.8 | 0.9 | 0.8 | 0.8 |
| 0, perfect outcome copy | 0.5 | 0 | 1 |
| $i$, pure phase shift | 0.5 | 1 | 0.5 |

**Counterexample.** A 50:50 Bell result need not mean decoherence. With overlap $i$, turn the measurement through $\pi/2$ and plus returns with probability one. In the ideal logical subspace, measuring both XX and XY recovers both quadratures. An unread copy still matters if it carries distinguishable physical states. Reversible control over the copy can in principle restore interference if the larger state stayed pure.

With independent identical environmental overlaps 0.99, 100 copies leave $V=0.36603234$, 1,000 leave $V=0.0000431712$. This gives a dynamical reason records look classical locally. It does not single out one branch [2].

### Level 4 · The nested-observer contradiction

The original single-friend case is not itself the 2018 Frauchiger–Renner theorem. In the extended experiment the assumptions are inference rules. Q permits specified probability-one inferences, C lets an agent adopt another agent’s certainty under the stated conditions, and S excludes incompatible certainties for one agent. The paper gives a no-go result for their joint use in that protocol [1]. Alternative treatments dispute which transfers are warranted [3]. A precise clock measurement tests a particular system and model. It cannot certify the universal rule Q for arbitrary agents [9].

Use $h,t$ for the first laboratory and $d,u$ for the second. The logical state and two “ok” outcomes are

$$
|\psi\rangle=\frac{|hd\rangle+|td\rangle+|tu\rangle}{\sqrt3},
\quad |\bar o\rangle=\frac{|h\rangle-|t\rangle}{\sqrt2},\quad
|o\rangle=\frac{|d\rangle-|u\rangle}{\sqrt2}.
$$

In the corresponding measurement contexts,

$$
P(\bar o,d)=0,\quad P(h,u)=0,\quad P(t,o)=0.
$$

The first is cancellation $1-1=0$, the second a missing component, the third cancellation $1-1=0$. A common table of outcomes would imply $\bar o\Rightarrow u\Rightarrow t\Rightarrow \neg o$. Yet

$$
P(\bar o,o)=\left|\frac{1-1+1}{2\sqrt3}\right|^2=\frac1{12}.
$$

The full table with rows and columns ordered ok, fail is $\frac1{12}\begin{pmatrix}1&1\\1&9\end{pmatrix}$. A useful check is $P(o\mid\bar o)=(1/12)/(1/6)=1/2$. Projecting the first lab on ok leaves the second in $-|u\rangle/\sqrt6$ before normalization. This gives the half directly. The zero assigned by the chained argument and this half differ precisely where certainty is moved between incompatible descriptions.

**Structural proposal.** Attach to each certainty the state preparation, time, record projector, accessible degrees of freedom and later instrument. Transport a certainty about a record through a channel $\mathcal E$ without changing its meaning when the relevant effect satisfies $\mathcal E^\dagger(P)=P$ on the stated domain, or calculate its conditional probability again for the actual protocol. For a memory projector in the logical subspace, a nonselective X test gives $\mathcal E^\dagger(P_0)=I/2$, whereas a Z test gives $P_0$. For multitime histories also check that interference between histories vanishes before adding probabilities. The rule retains ordinary agreement wherever records are compatible. It restricts unrestricted certainty transfer and does not satisfy all the original assumptions at once.

### Level 5 · Test the boundary instead of debating the labels

For a common context-independent assignment let $A,T,D,W$ denote the yes events first ok, tails, down, second ok. Each is zero or one. Every assignment satisfies

$$
AW\le AD+(1-T)(1-D)+TW.
$$

Indeed, if $A=W=1$, then either $D=1$, or $D=0$ with $T=0$, or $T=1$. Define the observable Hardy witness

$$
H=P(\bar o,o)-P(\bar o,d)-P(h,u)-P(t,o).
$$

Any common table gives $H\le0$. Quantum theory gives $1/12$ for the state above. These four probabilities use separate settings. This is a Hardy-style operational comparison. It does not reproduce every premise about reasoning agents. Failure of a common table is a more specific conclusion than the disappearance of objective reality.

**Two stress tests, with measurement bases fixed.**

* White noise $\rho=(1-p)|\psi\rangle\langle\psi|+pI_4/4$ gives $H=(1-7p)/12$. The violation vanishes at $p=1/7$. This fraction follows from four-dimensional mixing and these event counts.
* Independent real dephasing factors $r,s$ on the two record bases give $P(\bar o,o)=(3-2r-2s+2rs)/12$. Subtract $(1-r)/3$, zero and $(1-s)/3$ to obtain $H=(-5+2r+2s+2rs)/12$. For equal factors, positivity requires $r=s>(\sqrt{14}-2)/2=0.8708286934$. At zero coherence the joint ok event becomes more frequent, $1/4$, even though $H=-5/12$. Counting only that event would get the physics backwards.

All 16 deterministic assignments and a 101 by 101 dephasing grid were tested. These thresholds diagnose this witness. They are not universal thresholds for collapse or classicality.

### Level 6 · The Fibonacci bridge and its exact limit

The Ω42 law $T(a,b)=(b,a+b)\bmod9$ is invertible. Its fourth and fifth first-coordinate readings are $2a+3b$ and $3a+5b$. Set $a=2$ and $x_4=1$. Then $3b=6\bmod9$, allowing $b=2,5,8$. All three are $(2,2)$ modulo 3. The next readings are 7, 4 and 1 respectively. Both polynomial investigations used the 0.5.7 gateway, with 36 observation points and 45 held-out checks each. Both detached receipts replayed.

This explains partial information. It does **not** yet explain interference. A probability distribution on 81 pre-existing points, with four fixed binary response functions on each point, satisfies the preceding inequality pointwise and therefore on average. No choice of weights alone can deliver positive H. Context-dependent operations, coherent amplitudes or another change of assumptions is indispensable.

For an explicit translation, label the three survivors $e_0,e_1,e_2$. Add complex amplitudes and define the isometry $J:e_0\mapsto hd,\ e_1\mapsto td,\ e_2\mapsto tu$. Then $J^\dagger J=I_3$, and an equal coherent input gives the Frauchiger–Renner vector. An equal mixture gives the very same label frequencies, yet $P(\bar o,o)=1/4$ and $H=-5/12$. A three-point Fourier readout of $(1,1,0)/\sqrt2$ and $(1,-1,0)/\sqrt2$ gives $(2/3,1/6,1/6)$ and $(0,1/2,1/2)$, respectively. The map is deliberate, not uniquely selected. The complex structure, preparation, tensor product, measurements and Born rule are additions. A record label is not an amplitude.

The package’s quantum foundations reference provides an independent check at dimension 9. The maximally entangled state $\sum_{j=0}^{8}|jj\rangle/3$ has marginal $I/9$ with entropy $\log_2 9=3.169925$ bits. Projecting onto the prepared state returns 1 for the coherent state and $1/9$ for its diagonal mixture. The analogous two-level probabilities are 1 and 1/2.

### Level 7 · Why the golden ratio enters an optimized paradox

This is the known Hardy optimum [6], reached here by a direct derivation. It is a different experiment from changing the probabilities of the original fixed protocol. Take positive real amplitudes $a,b,c$ on $hd,td,tu$, with $a^2+b^2+c^2=1$. Change both ok directions to

$$
|\bar o\rangle=\frac{b|h\rangle-a|t\rangle}{\sqrt{a^2+b^2}},
\qquad |o\rangle=\frac{c|d\rangle-b|u\rangle}{\sqrt{b^2+c^2}} .
$$

The three zeros still hold. The surviving amplitude has numerator $abc-abc+abc=abc$. Write $x=a^2,y=b^2,z=c^2$. The success probability is

$$
p=\frac{xyz}{(x+y)(y+z)}=\frac{y\,xz}{y+xz}.
$$

At fixed y it increases with $xz$, hence $x=z=(1-y)/2$. This leaves

$$
p(y)=\frac{y(1-y)^2}{(1+y)^2},
\qquad p'(y)=\frac{(1-y)(1-4y-y^2)}{(1+y)^3}.
$$

The endpoints give 0. The positive critical point gives the maximum. With $\varphi=(1+\sqrt5)/2$,

$$
(x,y,z)=(\varphi^{-2},\varphi^{-3},\varphi^{-2})
=(0.3819660113,0.2360679775,0.3819660113),
\quad p_{\max}=\varphi^{-5}=0.09016994375 .
$$

This is an 8.204% relative increase in event probability over $1/12$, not a change in AI performance. The real lift of the Fibonacci update has characteristic equation $\lambda^2-\lambda-1=0$. Its positive eigenvalue is $\varphi$. Substituting $y=(F_{n-1}/F_n)^3$ in the optimized family gives 0.07561728 at $n=3$, 0.08978809 at $n=5$, 0.09016872 at $n=8$ and 0.09016994320 at $n=12$. Real convergence here uses the integer lift. Modular residues alone do not converge to the golden ratio.

**A second geometrical route.** In the KCBS pentagon [7], take five unit vectors

$$
v_j=(\sqrt q,\sqrt{1-q}\cos(4\pi j/5),\sqrt{1-q}\sin(4\pi j/5)),\quad q=1/\sqrt5.
$$

Successive vectors are orthogonal because $q+(1-q)\cos144^\circ=0$. A noncontextual assignment selects at most two vertices. In state $(1,0,0)$ the sum of the five projection probabilities is $5q=\sqrt5$. The excess is therefore **exactly the optimal middle weight** $y_*=\sqrt5-2=\varphi^{-3}$ above. This is an algebraic link between two different probability constructions. The pentagon supplies the useful fivefold geometry here. It does not identify the two devices, entail a Penrose tiling of physical space or establish the origin of experience.

## III. Comparison, ΩREFLEX and conclusion

**Agreement.** The fixed feature in the Classic reading is the durable agreement of records. The joint phase is invisible to a local observer. A later operation determines which distinctions remain available. **Refinement.** Distinguish a nondemolition test of a known joint eigenstate from reversing the preparation, and distinguish a neutral flag from an outcome-bearing copy. **Boundary.** The original question presents an incomplete choice. Objectivity of comparable records, uniqueness of experience, universal unitary dynamics and unrestricted transfer of certainties are different propositions.

**Born probabilities.** The numerical calculations assumed the Born rule. If the weight assigned to a component depends only on squared norm $x$, is nonnegative, normalized at 1 and additive under orthogonal refinement, then $f(1/n)=1/n$ and $f(m/n)=m/n$. Monotonicity extends this to $f(x)=x$. This conditional argument explains why the stipulated refinement rule gives probability 1/2 for equal weights. It does not explain why a particular outcome is experienced or derive those assumptions from T.

**ΩREFLEX.** A1 anchor, A2 arms, A3 format and A4 congruence all passed the Edition 1 checks. This verifies the stated structural requirements. The numerical replay is separate. The claim about a physical mechanism producing one unique outcome remains unresolved. The results make no use of consciousness as a dynamical collapse operator.

**A practical next experiment.** Prepare the correlated pair, use a third register as an optional copied flag, and compare neutral flag, orthogonal result flag and a known phase shift. Use different identically prepared runs for record agreement, XX and XY. Predict $(ZZ,XX,XY)=(1,1,0),(1,0,0),(1,0,1)$ respectively. Test a reversible uncopy before interference to distinguish a recoverable record from unexplained loss. This is a quantum-register analogue. It supplies no evidence about conscious observers by itself.

**Integrated conclusion.** A certainty is safe to pass on when its evidential conditions survive or when the new experiment independently warrants it. The operational puzzle is soluble. The deeper selection problem remains open. Ω42 contributes a testable way to track which distinctions were lost, and the precise point where a classical list of possibilities ceases to suffice.

## Reading and replay

1. [Frauchiger and Renner, Quantum theory cannot consistently describe the use of itself](https://www.nature.com/articles/s41467-018-05739-8) (2018).
2. [Stanford Encyclopedia of Philosophy, The Role of Decoherence in Quantum Mechanics](https://plato.stanford.edu/entries/qm-decoherence/).
3. [A contrasting analysis of the inference rules](https://arxiv.org/abs/1809.08070).
4. [Englert, Fringe Visibility and Which-Way Information](https://doi.org/10.1103/PhysRevLett.77.2154).
5. [A no-go theorem for the persistent reality of Wigner’s friend’s perception](https://www.nature.com/articles/s42005-021-00589-1).
6. [Hardy’s maximum, §4.4](https://arxiv.org/abs/1610.01152) and [Destructive interference as the origin of the Hardy scenario](https://doi.org/10.1088/1367-2630/ad6029).
7. [Contextuality in Quantum Mechanics: Testing the Klyachko Inequality](https://arxiv.org/abs/1006.0500).
8. [Contextuality and the Frauchiger–Renner paradox](https://arxiv.org/abs/2409.05491).
9. [NIST, optical clock frequency ratios and uncertainty](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18).

Inside the evidence bundle, run python physics.py with NumPy to reproduce the numerical checks. See REPLAY.md for the independent Navigator steps. Classic record produced and sealed before the PenTOME calculation. No human-subject experiment, third-party qualification or claim of new priority.

