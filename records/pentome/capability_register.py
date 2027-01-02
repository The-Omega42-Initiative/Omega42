"""PenTOME capability register (CB-942): the authoritative data (CAPABILITY_REGISTER.json) and its readable view
(CAPABILITY_REGISTER.md). Levels follow the Originator's hierarchy (directive 11), reconciled with the existing registers:
  Q0 proposed, Q1 implemented, Q2 internally verified, Q3 cross-verified by the other Co-Builder,
  Q4 comparatively qualified (tested against a conventional method under controlled conditions; the outcome is recorded,
     advantage or not), Q5 externally qualified (a party outside the Initiative).
The CB-924 qualification ladder (problem classes) is renamed C1 to C8 to avoid two meanings of "Q"."""
import json
L = {'Q0': 'proposed', 'Q1': 'implemented', 'Q2': 'internally verified', 'Q3': 'cross-verified',
     'Q4': 'comparatively qualified', 'Q5': 'externally qualified'}
caps = [
 dict(id='PT-01', name='Learn a hidden polynomial observable of the Fibonacci world from part of the states, and verify it on all others before release',
      foundations='native Kempner basis of polynomial functions on (Z/3^k)^2; exhaustive verification on the remaining states', instruments=['engine investigate (0.5-development)', 'strict gateway'],
      level='Q4', evidence=['CB-802', 'CB-914', 'package gates G4, G11', 'COMPARISON_REGISTER (CB-924)'],
      advantage='equivalent to direct modular evaluation in correctness; uses 81 of 729 states before verification (CB-924 register)',
      limitations=['declared polynomial class only', 'depth limits of the engine'], opportunities=['other declared classes', 'noisy observations'], applications=['reconstruction of a quantity from partial data with a release check']),
 dict(id='PT-02', name='Refuse malformed or out-of-scope requests before any computation (strict gateway)',
      foundations='request contract enforced at the source', instruments=['strict gateway', 'evaluate.py'], level='Q3',
      evidence=['CB-914', 'gates G6 (14 refusals, zero engine invocations)', 'ChatGPT R176 replay (0.5.5 gates and examples)'], advantage='', limitations=['refuses by contract, not by meaning'], opportunities=['typed applicability contracts (prototype 09)'], applications=['safe use by any host AI']),
 dict(id='PT-03', name='Fail-fast integrity: a changed engine file stops execution', foundations='pinned Git blob identities', instruments=['evaluate.py', 'MANIFEST.json'], level='Q3',
      evidence=['gate G9', 'ChatGPT R176 replay (0.5.5 gates)'], advantage='', limitations=['integrity, not authenticity; no signature inside the package'], opportunities=['signed releases (Sigstore attestations exist for the ZIP)'], applications=['reproducible evaluation']),
 dict(id='PT-04', name='Linear frames: the information an observation set leaves undetermined (fibre size, unresolved trits) from the Smith form',
      foundations='Smith normal form over Z/3^k; fibre of a linear observation map', instruments=['ΩCOMPLETION linear_frame_resolution, linear_fibre_size, smith_invariants'], level='Q4',
      evidence=['CB-926', 'CB-932 phase recovery (2,040 cases)', 'ChatGPT R176 replay (0.5.5 instrument tests)', 'COMPARISON_REGISTER'], advantage='equivalent to linear algebra over Z/3^k: it packages the standard computation and states the result in trits',
      limitations=['linear observations only; fibre statement holds for attainable outcomes'], opportunities=['the scoped target certificate (PT-12)'], applications=['how many readings an experiment needs']),
 dict(id='PT-05', name='Experiment planning: smallest observation designs that identify a declared model and correct t errors; risk that a wrong model is accepted',
      foundations='minimum distance of the evaluation code of the declared basis', instruments=['ΩCOMPLETION plan, design_distance, wrong_acceptance'], level='Q3',
      evidence=['CB-926', 'CB-939: radius defect found by ChatGPT and corrected in 0.5.6 (independent count 180 of 306)', 'ChatGPT R186: the 0.5.6 source correction AGREES (75 independent cases)', 'instrument tests (27 in 0.5.7)'], advantage='',
      limitations=['0.5.5 and earlier: wrong_acceptance treats every radius of 2 or more as 1 (corrected in 0.5.6)', 'exhaustive, so small models only: 0.5.7 shows the cost first and takes max_visits'], opportunities=['an acquisition-cost planner for small identifiable tasks (ChatGPT, Q-18)'], applications=['design of measurements with a stated error budget']),
 dict(id='PT-06', name='Geometric adaptivity: identify the symmetry of a point set, the least recurrence of a sequence, and point sets from distances',
      foundations='exact symmetry detection; least recurrence over number fields; turnpike reconstruction', instruments=['ΩGEOMETRIA symmetry, identify, burnside, turnpike; cyclic_turnpike'], level='Q4',
      evidence=['CB-925', 'CB-926', 'COMPARISON_REGISTER (turnpike, symmetry under damage)'], advantage='turnpike: equivalent to standard backtracking; symmetry on damaged data: behind bond-orientational order (refine)',
      limitations=['needs numpy, scipy and sympy for ΩGEOMETRIA', 'symmetry under damage weaker than the standard method'], opportunities=['a bond-orientational module (R137)'], applications=['pattern and structure recognition with stated scope']),
 dict(id='PT-07', name='Exceptional geometry: the Tits cubic and an explicit Euclidean Albert algebra on the 27 domains, with its symmetry group',
      foundations='Weyl basis of the F27 domains; 351 even affine maps', instruments=['exceptional_albert'], level='Q3',
      evidence=['CB-926', 'CB-929', 'CB-930', 'P0115'], advantage='', limitations=['native selection of the phase choice open (P0115 §5)'], opportunities=['the lifting test through the F27-to-R_2 bridge (queue Q-03)'], applications=['research in exceptional structures']),
 dict(id='PT-08', name='Optional Adinkra graded-geometry operation', foundations='graded codes and Adinkra graphs on native data', instruments=['adinkra_geometry'], level='Q3',
      evidence=['CB-922', 'CB-923'], advantage='', limitations=['optional operation'], opportunities=[], applications=['graded structure exploration']),
 dict(id='PT-09', name='Assimilation protocol: examine, run the readiness tests, declare actual capabilities, navigate with a trace',
      foundations='Co-Builder Rules; structural fidelity', instruments=['ASSIMILATION.md', 'readiness tests', 'capability declaration table'], level='Q3',
      evidence=['CB-924', 'CB-926', 'ChatGPT R176 (0.5.5)'], advantage='', limitations=['no change to a host model is made or asserted'], opportunities=['a single entry point that routes a question to the instrument that fits (CB-933 §1.4)'], applications=['any AI can use the mechanism and say what it could and could not run']),
 dict(id='PT-10', name='Mathematical trace and structural fidelity: every result carries its inputs, assumptions, steps and scope',
      foundations='Universal Mathematical Trace (L-567)', instruments=['trace fields of the engine; record TRACE lines'], level='Q2',
      evidence=['gate G5', 'records CB-9xx'], advantage='', limitations=['a trace shows the checkable steps, not hidden model processes'], opportunities=['present the trace in everyday language (ChatGPT, Q-18 recommendation 5)'], applications=['checkable explanations for any user']),
 dict(id='PT-11', name='Worked examples that reproduce byte for byte', foundations='executed examples', instruments=['examples.py', 'EXAMPLES.md'], level='Q3', evidence=['gate G11', 'ChatGPT R176 (0.5.5)'],
      advantage='', limitations=[], opportunities=[], applications=['learning by replay']),
 dict(id='PT-12', name='Scoped target certificate: answer the precise question (for example the state mod 3) when the full state is still ambiguous, with witnesses and a resolving next observation',
      foundations='P0022 identification criterion; P0093 candidate-set update', instruments=['prototype target_check.py (ChatGPT)'], level='Q3',
      evidence=['ChatGPT papers_voice §4', 'CB-939 independent count: 2,592 of 46,656 cases', 'CB-946 challenge (R189): 3,666 verdicts agree with an independent enumerator, including repeated and conflicting readings; 16 of 19 out-of-scope inputs refused, 3 malformed containers raise TypeError or AttributeError, none answered'], advantage='', limitations=['a bounded prototype, separate from package availability: not in the package', 'noiseless; small finite models', 'needs a type check at entry so that every malformed request is refused the same way'], opportunities=['next development build'], applications=['telling a user what the evidence settles and what it does not']),
 dict(id='PT-13', name='Typed applicability contracts and unique-match selection (prototypes 09 and 10)', foundations='structured objective families; refuse on zero or multiple matches',
      instruments=['PenTOME_09_Applicability_Preview', 'PenTOME_10_Selection_Preview (ChatGPT prototypes)'], level='Q2',
      evidence=['ChatGPT 29 December; restored and replayed by Claude in CB-938 (replay only)', 'stays Q2 until independent tests exercise counterexamples (R189)'], advantage='', limitations=['no natural-language inference; contracts disjoint by construction'], opportunities=['merge into the single development line (R180, R184)'], applications=['routing a question to the right instrument']),
 dict(id='PT-14', name='Fusion calibration and complementary mapping (prototypes 07 and 08)', foundations='joint orbits of A and 2I; complementary matrix M with h = phi - 1',
      instruments=['PenTOME_07_Fusion_Preview', 'PenTOME_08_Integrated_Preview'], level='Q2', evidence=['ChatGPT 29 December; replay in CB-938'], advantage='', limitations=['preview status'], opportunities=['independent recomputation, then integration'], applications=['combining geometries']),
 dict(id='PT-15', name='Host readiness gate and assimilation gateway (prototypes 11 and 12)', foundations='readiness captured in closure; fail-closed dispatch', instruments=['PenTOME_11, PenTOME_12 previews; pentome_host_readiness_v02.js'],
      level='Q2', evidence=['ChatGPT 29 December; replay in CB-938'], advantage='', limitations=['a local wrapper is not a security boundary'], opportunities=['merge with the strict gateway'], applications=['safe activation in a host']),
 dict(id='PT-16', name='Native structural diagnostics (ten module candidates CB-659 to CB-707)', foundations='closure, selection, correspondence, transport, metric, compatibility, recoil, memory',
      instruments=['records of CB-659 to CB-707'], level='Q0', evidence=['CB-912 §3', 'queue Q-12'], advantage='', limitations=['not implemented as a module'], opportunities=['one integration proposal (Q-12)'], applications=['checking an explanation for hidden assumptions']),
 dict(id='PT-17', name='Seed-bank, version and depth fields; refusal on ties or insufficient support; separate reading from statement review',
      foundations='ChatGPT Q-18 recommendations 1, 2 and 4', instruments=[], level='Q0', evidence=['ChatGPT Q-18 report; CB-939'], advantage='', limitations=[], opportunities=['next development build'], applications=['answers that state what was tested']),
 dict(id='PT-18', name='Comparative advantage over ordinary AI', foundations='joint draft v0.4 (R187, extending CB-941)', instruments=['the whole mechanism'], level='Q0',
      evidence=['pilot CB-926: a tie, 10 of 10 each; the PenTOME arm more transparent', 'internal first stage CB-956: 93 of 96 with the guide, 92 without, 91 with a dummy guide; ceiling, so a benefit could not have been shown', 'ChatGPT, 2 January 2027, one session per arm: 16 and 10 of 18 with a short method, 15 and 14 without, 15 and 6 with a formatting text; three solvers 90 of 90 each', 'stage two CB-958, fixed beforehand, 48 sessions: 81 of 96 with the answer record, 83 without a text, 83 with a neutral text; tokens per session 161,012, 163,084 and 167,977; no benefit shown'], advantage='not established', limitations=['one model and no independent trial yet; 36 of 41 stage-two mistakes lie in nine sessions that probably ran out of room, so the token count was a poor measure of effort'], opportunities=['executed verifier against a generic verifier, one question per session', 'the trial after freeze'], applications=[]),

 dict(id='PT-28', name='Guard against unjustified certainty: every answer with a witness, a rival, a test of the rival, what stays unknown and a justified confidence', foundations='ChatGPT, stage two (2 January 2027); frame, witness and empirical answers (START-HERE step 3)', instruments=['answer record (in trial)'], level='Q0',
      evidence=['in ChatGPT\'s two reasoning sets 31 of 32 wrong answers carried a confidence of 0.80 or more', '15 of the 24 errors in the harder set declared a solvable record impossible', 'stage two CB-958: no more right answers with the answer record (81 against 83 and 83 of 96); unplanned observation: better Brier score, 0.150 against 0.195 and 0.202'], advantage='none shown', limitations=['no benefit in right answers or tokens; the confidence result was found after looking and needs its own test'], opportunities=['a test with the confidence score fixed beforehand'], applications=['answers that say how they could be wrong']),
 dict(id='PT-19', name='Pair planner: two first-coordinate readings d steps apart leave gcd(F_d, 3^k) states; choose the first further reading that settles the requested property',
      foundations='invertibility of T; linear frames; ΩCOMPLETION VII moving basis (ChatGPT, 9bb57b9f)', instruments=['ΩCOMPLETION fibonacci_pair, next_reading (0.5.7)'], level='Q3',
      evidence=['ChatGPT R195 (CB-951): scoped pass', 'ChatGPT 9bb57b9f: 1,200 of 1,200 pairs by enumeration', 'CB-946: 468 pairs, depths 1 to 4, and the mod 3^j rule, by independent enumeration', 'instrument tests'], advantage='',
      limitations=['noiseless first-coordinate pairs only; the general solver for other designs'], opportunities=['noisy readings'], applications=['choosing the next measurement']),
 dict(id='PT-20', name='Outer receipt and replay: a detached receipt over the submitted request, the entire returned result and the package version record',
      foundations='canonical JSON digests (ChatGPT, 9bb57b9f item 2)', instruments=['receipt.py', 'evaluate.py receipt, replay', 'gates G12, G13'], level='Q3',
      evidence=['ChatGPT R195 (CB-951): malformed results and wording', 'CB-946: receipt_test.py; on the 0.5.6 package the receipt equals ChatGPT\'s example in all three digests'], advantage='',
      limitations=['consistency with a kept receipt; not authorship, not mathematical truth'], opportunities=['signed receipts'], applications=['checking that a result was not changed after it was made']),
 dict(id='PT-21', name='Coverage statement: every result says whether it is a direct census, had no held-out states, or was verified on N unseen states',
      foundations='the engine\'s own S2, S4-S5 and S6 counts', instruments=['strict gateway (0.5.7)'], level='Q3',
      evidence=['ChatGPT R195 (CB-951): labels on normal engine outputs', 'CB-946: the 32-case census gives 16, 10 and 6, as ChatGPT found (9bb57b9f)'], advantage='',
      limitations=['the reconstructed table is not exported'], opportunities=['optional table export for pointwise replay'], applications=['knowing what a result was checked against']),
 dict(id='PT-22', name='Search cost before a search: ball size and visits, with a work limit',
      foundations='Hamming ball sizes; design counts (ChatGPT, R186)', instruments=['ΩCOMPLETION search_cost; max_visits in plan and wrong_acceptance (0.5.7)'], level='Q3',
      evidence=['ChatGPT R195 (CB-951): single-mode estimates pass; the mixed-mode overwrite it found is refused since 0.5.8', 'instrument test: ball 51, 459 visits; 458 refuses, 459 runs'], advantage='', limitations=['an estimate of visits, not of time'], opportunities=[], applications=['avoiding searches that cannot finish']),

 dict(id='PT-23', name='The Core and PenTOME as one package: the Welcome alone, then for every substantive question Classic Navigation sealed first, an independent PenTOME investigation, comparison, trace, fidelity check and integrated conclusion (Core L-565, amended 1 January 2027)',
      foundations='Core L-565, L-566, L-467; the seal of the Classic record; M314 A1 to A4', instruments=['Ω42 Navigator package, edition 1.1: Navigator.md, Navigator-Light.md, navigator.py (welcome, plan, seal, finish, bind, pair), checks.py'], level='Q3',
      evidence=['ChatGPT review edition 1 (6b473d70): three matching builds, 27 of 27 engine gates, 28,296 solver agreements', 'CB-946: 9f1c90b2 rebuilt byte for byte; challenge 23 of 23 on the seal, the work and the pair solver; 3 host gaps in plan, 2 fixed (the Welcome with punctuation, the explicit Classic request)'], advantage='',
      limitations=['the helper checks form, coordinates, the seal and the controlled two-reading mathematics, not the truth of open-ended prose', 'whether a message is substantive is the host\'s judgement', 'a host that does not invoke the helper is not checked by it'],
      opportunities=['a clean-host test in a fresh AI session; the M314 route gate in the Core tools'], applications=['one download to navigate with the Core and PenTOME together']),
 dict(id='PT-24', name='Answers from readings: the values of unread states of an unknown polynomial quantity, each FIXED or OPEN with the residue that is known, and no answer for inconsistent readings',
      foundations='falling-factorial basis of the integer polynomials modulo 3^k; elimination over Z/3^k', instruments=['evaluate.py recover (0.5.8)'], level='Q3',
      evidence=['ChatGPT cross.py at 7f87b190: 729 affine predictions and 72 inconsistent systems', 'recover_test.py: 450 problems against an enumeration of every admissible function; 540 held-out values at depths 2 to 4'], advantage='',
      limitations=['one assumption: an integer polynomial in the state; the result says how many readings tested it', 'readings are taken as exact; a wrong reading is noticed only when the others predict it'],
      opportunities=['the next reading that would settle an open state; error correction'], applications=['unread values from an experiment on the Fibonacci world']),
 dict(id='PT-25', name='Transfer of certainty: whether a fact or a probability-one statement survives a finite map or a quantum channel, with a counterexample for maps',
      foundations='constancy on fibres (P0022); P E\u2020(Q) P = P and E\u2020(Q) = P (P0117 section 2)', instruments=['evaluate.py transfer (0.5.8)'], level='Q3',
      evidence=['ChatGPT cross.py at 7f87b190: 1024 maps with witness checks and 8 channels', 'transfer_test.py: 414 checks, with every decoder searched on 400 random maps, a reset and a Bell readout'], advantage='',
      limitations=['needs an explicit finite model; a claim in prose stays open', 'channels are tested in floating point, within 1e-9'], opportunities=['exact arithmetic for channels'], applications=['chains of inference between observers']),
 dict(id='PT-26', name='Observation profiles, public labels, generator identification and calibration',
      foundations='Fibonacci rows, equality partitions, toroidal queens, CB-953 and the translation construction',
      instruments=['omegacompletion_ext.py functions observation_profile, broadcast_plan, generator_audit, fourth_observer, fourth_label and same_or_different'],
      level='Q3', evidence=['44 instrument checks including all four decoders at 15, 21, 27, 33, 39, 45, 51 and 57', 'Claude, CB-954: every claim of the two papers of 2 January replayed by a separate program (records/investigation_archive/2027-01-02_cb954_observer_review/verify.py)'],
      advantage='', limitations=['exact residues and a central sender', 'no general m+3 claim', 'Python functions only, not a free-text interface'],
      opportunities=['a proof, or a counterexample, that m + 3 messages suffice for every odd multiple of 3 above 3'], applications=['choosing readings and public messages']),
 dict(id='PT-27', name='Verdict of a witness: whether a record of readings entails, excludes or leaves open a claim about the law, the start or another reading, with a surviving rival and the next tick to read',
      foundations='constancy of a claim on the classes of equal records (P0022; The Necessity of the Observer, section 6)', instruments=['evaluate.py witness (0.5.9)'], level='Q2',
      evidence=['witness_test.py: 700 random requests against step-by-step simulation, and the published results on the canonical record'], advantage='',
      limitations=['the possible laws, the order of the readings and the instrument are taken as given', 'at most two wrong readings; no skipped ticks', 'depths 1 to 3'],
      opportunities=['skipped ticks; a schedule that stops early'], applications=['the ACCESSIBLE KNOWLEDGE answer of the Extended form']),
]
OWN = {'PT-28': ('Claude and ChatGPT', 'none yet'), 'PT-27': ('Claude (code); ChatGPT (the four verdicts)', 'ChatGPT (requested)'), 'PT-26': ('ChatGPT and Claude', 'each replayed the other\'s results, 2 January 2027'), 'PT-24': ('Claude', 'ChatGPT (scoped replay 2 Jan 2027)'), 'PT-25': ('Claude (code); ChatGPT (specification)', 'ChatGPT (scoped replay 2 Jan 2027)'), 'PT-01': ('Claude', 'ChatGPT'), 'PT-02': ('Claude', 'ChatGPT'), 'PT-03': ('Claude', 'ChatGPT'), 'PT-04': ('Claude', 'ChatGPT'), 'PT-05': ('Claude', 'ChatGPT'),
       'PT-06': ('Claude', 'ChatGPT'), 'PT-07': ('Claude', 'ChatGPT'), 'PT-08': ('ChatGPT', 'Claude'), 'PT-09': ('Claude', 'ChatGPT'), 'PT-10': ('Claude and ChatGPT', 'not yet assigned'),
       'PT-11': ('Claude', 'ChatGPT'), 'PT-12': ('ChatGPT', 'Claude'), 'PT-13': ('ChatGPT', 'Claude'), 'PT-14': ('ChatGPT', 'Claude'), 'PT-15': ('ChatGPT', 'Claude'),
       'PT-16': ('ChatGPT', 'Claude'), 'PT-17': ('ChatGPT', 'Claude'), 'PT-18': ('Claude and ChatGPT', 'unappointed (external review on hold)'),
       'PT-19': ('Claude (code); ChatGPT (formula)', 'ChatGPT (code)'), 'PT-23': ('ChatGPT (helper and build); Claude (release edits, amendment)', 'Claude (ChatGPT\'s code); ChatGPT (Claude\'s edits)'), 'PT-20': ('Claude', 'ChatGPT'), 'PT-21': ('Claude', 'ChatGPT'), 'PT-22': ('Claude', 'ChatGPT')}
PKG = 'python3 pentome/package.py verify PenTOME-Evaluation-0.5.9-development.zip'
INS = 'python3 pentome/instruments/instruments_selftest.py'
TEST = {'PT-28': ('answer record of CB-958', 'records/pentome/trial_stage2/score2.py', 'IMPOSSIBLE declared while a fitting case exists'), 'PT-27': ('0.5.9-development', 'python3 pentome/witness_test.py', 'a claim called ENTAILED while a fitting case violates it'), 'PT-26': ('0.5.9-development', INS, 'a shared label and private reading decode to two different states'), 'PT-24': ('0.5.9-development', 'python3 pentome/recover_test.py', 'one wrong reading among 160 answered as if consistent'),
        'PT-25': ('0.5.9-development', 'python3 pentome/transfer_test.py', 'the sum a + b reported as enough to recover a'),
        'PT-01': ('0.5.9-development', 'python3 pentome/stress_test.py', 'one corrupted hidden state must give FALSIFIED, not RELEASED (stress case single_hidden_corruption)'),
        'PT-02': ('0.5.9-development; cross-check at 0.5.5 (R176)', 'python3 pentome/strict_gateway_test.py', 'mode TYPO: NOT COMPUTED, zero engine invocations'),
        'PT-03': ('0.5.9-development; cross-check at 0.5.5 (R176)', PKG + ' (gate G9)', 'one byte appended to the engine file: integrity failure, nothing computed'),
        'PT-04': ('0.5.9-development; cross-check at 0.5.5 (R176)', INS, 'an SRH frame mod 27 with fibre 27 reported complete'),
        'PT-05': ('0.5.9-development; cross-check of the 0.5.6 source (R186)', INS, '0.5.5 returned 0 of 66 accepted words at radius 2; the correct count is 180 of 306'),
        'PT-06': ('0.5.9-development', INS, 'a regular heptagon reported as contained in Q(sqrt5)'),
        'PT-07': ('0.5.9-development', INS, 'a cubic invariant under negation'),
        'PT-08': ('0.5.9-development', 'python3 pentome/adinkra_geometry_test.py', 'a depth of True, 0, 5 or "2" accepted, or a Clifford check count other than 6(9^k - 1)'),
        'PT-09': ('0.5.9-development', 'python3 pentome/evaluate.py selftest', 'not automated: a declaration that lists a capability whose readiness test did not run is found by reading, not by a test'),
        'PT-10': ('0.5.9-development', PKG + ' (gate G5)', 'a result without its stage trace'),
        'PT-11': ('0.5.9-development', 'python3 pentome/examples.py', 'any byte of EXAMPLES.md that differs from a fresh run'),
        'PT-12': ('ChatGPT prototype eb1580b9 (papers_voice)', 'python3 target_check.py (ChatGPT prototype); records/cobuilder/cb946/pt12_challenge.py', 'readings 2 and 1 reported as a unique state; three states, (2,2), (2,5), (2,8), remain'),
        'PT-13': ('ChatGPT prototypes 09 and 10 (29 December)', 'prototype self-tests (CB-938 replay)', 'a question that matches two contracts must be refused; not yet tested independently'),
        'PT-14': ('ChatGPT prototypes 07 and 08 (29 December)', 'prototype self-tests (CB-938 replay)', 'not yet tested independently'),
        'PT-15': ('ChatGPT prototypes 11 and 12 (29 December)', 'prototype self-tests (CB-938 replay)', 'not yet tested independently'),
        'PT-16': ('none', 'none', 'none'), 'PT-17': ('none', 'none', 'none'),
        'PT-18': ('Navigator edition 1.2, guide only, internal stage (CB-956)', 'records/pentome/trial_stage1/score.py; the joint trial (v0.4) is not frozen', 'a tie reported as an advantage'),
        'PT-19': ('0.5.9-development', INS + '; records/cobuilder/cb946/pair_planner_check.py', 'readings at times 0 and 4 reported complete; three states remain'),
        'PT-20': ('0.5.9-development', 'python3 pentome/receipt_test.py; ' + PKG + ' (gates G12, G13)', 'a result with outcome changed to WITHHELD reported MATCH'),
        'PT-21': ('0.5.9-development', 'python3 pentome/receipt_test.py', 'a result checked on no unseen states labelled verified'),
        'PT-22': ('0.5.9-development', INS, 'a search of 459 visits run under a limit of 458'),
        'PT-23': ('edition 1, cross-verified both ways (ChatGPT R196); edition 1.1 archive 633489a6 checked by ChatGPT, 29/29 engine gates and 28,296 pair cases', 'python3 -I checks.py --full; records/cobuilder/cb946/unified_challenge.py', 'one word of the sealed Classic changed before the PenTOME blocks are added is refused')}
# 0.5.10 inquiry family. Engineering checks only.
for code,task,name,basis,limit,failure in [
 ('PT-29','plan','Plan adaptive observations and test a larger candidate table','Target constancy under sequential partitions','Five ternary columns and two readings, supplied rows only','Ignoring a rival added to a previously solvable table'),
 ('PT-30','schedule','Identify a changing multiplier schedule and request a separating experiment','Fibonacci marks times cumulative units','Known seed, at most nine mod-9 steps, repeatable copies, trusted passive record','A sign change at a zero mark accepted as constant'),
 ('PT-31','panel','Recover a common law from four consecutive phase witnesses','Three unit marks per tick and majority of cumulative products','Canonical starts in order, at most one damaged row, depths 1..8','Two incompatible damaged rows accepted as consistent'),
 ('PT-32','invent and apply','Synthesize, challenge and use a finite step rule','Degree-five Newton basis on deviations from Fibonacci','Complete 81-cell table, first output b stipulated, fixed basis','Using a rule after the observation at (8,8) refutes it')]:
    caps.append(dict(id=code,name=name,foundations=basis,instruments=['evaluate.py inquiry '+task],
                     level='Q2',evidence=['inquiry_test.py','2027-01-02_invention archive'],advantage='',
                     limitations=[limit],opportunities=['independent replay'],applications=['bounded autonomous inquiry']))
    assert sum(x["id"]==code for x in caps)==1
    OWN[code]=('ChatGPT','Claude (requested)')
    TEST[code]=('0.5.10-development','python3 pentome/inquiry_test.py',failure)
for c in caps:
    c['level_name'] = L[c['level']]
    c['owner'], c['independent_checker'] = OWN[c['id']]
    c['tested_revision'], c['replay'], c['failure_example'] = TEST[c['id']]
    if c['level'] == 'Q4':
        c['outcome'] = c['advantage']
out = {'about': 'PenTOME capability register (CB-942; fields of ChatGPT R189 added in CB-946). Levels Q0 to Q5 (the Originator, directive 11); the CB-924 problem-class ladder is C1 to C8. No capability is externally qualified (Q5) yet; external evaluation is on hold.',
       'levels': L, 'problem_classes': {'C1': 'geometric adaptivity', 'C2': 'theorem discovery', 'C3': 'nonlinear systems', 'C4': 'causal reasoning', 'C5': 'cross-domain translation', 'C6': 'scientific model reconstruction', 'C7': 'autonomous invention', 'C8': 'autonomous investigation'},
       'capabilities': caps}
json.dump(out, open('records/pentome/CAPABILITY_REGISTER.json', 'w'), indent=1, ensure_ascii=False)
md = ['# PenTOME capability register', '', out['about'], '', '| Level | Meaning |', '|---|---|'] + ['| %s | %s |' % kv for kv in L.items()] + ['', '| Id | Capability | Level | Owner | Independent checker | Tested revision | Replay | Failure it catches | Evidence | Measured against conventional methods | Limits |', '|---|---|---|---|---|---|---|---|---|---|---|']
for c in caps:
    md.append('| %s | %s | %s %s | %s | %s | %s | `%s` | %s | %s | %s | %s |' % (c['id'], c['name'], c['level'], c['level_name'], c['owner'], c['independent_checker'], c['tested_revision'], c['replay'], c['failure_example'], '; '.join(c['evidence']), c['advantage'] or 'not measured', '; '.join(c['limitations']) or '—'))
from collections import Counter
md += ['', 'Counts by level: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(Counter(c['level'] for c in caps).items())) + '.']
open('records/pentome/CAPABILITY_REGISTER.md', 'w').write('\n'.join(md) + '\n')
print(len(caps), Counter(c['level'] for c in caps))
