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
      evidence=['CB-914', 'gates G6 (14 refusals, zero engine invocations)', 'ChatGPT R176 replay of 0.5.5'], advantage='', limitations=['refuses by contract, not by meaning'], opportunities=['typed applicability contracts (prototype 09)'], applications=['safe use by any host AI']),
 dict(id='PT-03', name='Fail-fast integrity: a changed engine file stops execution', foundations='pinned Git blob identities', instruments=['evaluate.py', 'MANIFEST.json'], level='Q3',
      evidence=['gate G9', 'ChatGPT R176 replay'], advantage='', limitations=['integrity, not authenticity; no signature inside the package'], opportunities=['signed releases (Sigstore attestations exist for the ZIP)'], applications=['reproducible evaluation']),
 dict(id='PT-04', name='Linear frames: the information an observation set leaves undetermined (fibre size, unresolved trits) from the Smith form',
      foundations='Smith normal form over Z/3^k; fibre of a linear observation map', instruments=['ΩCOMPLETION linear_frame_resolution, linear_fibre_size, smith_invariants'], level='Q4',
      evidence=['CB-926', 'CB-932 phase recovery (2,040 cases)', 'ChatGPT R176 replay', 'COMPARISON_REGISTER'], advantage='equivalent to linear algebra over Z/3^k: it packages the standard computation and states the result in trits',
      limitations=['linear observations only; fibre statement holds for attainable outcomes'], opportunities=['the scoped target certificate (PT-12)'], applications=['how many readings an experiment needs']),
 dict(id='PT-05', name='Experiment planning: smallest observation designs that identify a declared model and correct t errors; risk that a wrong model is accepted',
      foundations='minimum distance of the evaluation code of the declared basis', instruments=['ΩCOMPLETION plan, design_distance, wrong_acceptance'], level='Q3',
      evidence=['CB-926', 'CB-939: radius defect found by ChatGPT and corrected in 0.5.6 (independent count 180 of 306)', 'readiness tests (24)'], advantage='',
      limitations=['0.5.5 and earlier: wrong_acceptance treats every radius of 2 or more as 1 (corrected in 0.5.6)', 'exhaustive, so small models only'], opportunities=['an acquisition-cost planner for small identifiable tasks (ChatGPT, Q-18)'], applications=['design of measurements with a stated error budget']),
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
      evidence=['CB-924', 'CB-926', 'ChatGPT R176'], advantage='', limitations=['no change to a host model is made or asserted'], opportunities=['a single entry point that routes a question to the instrument that fits (CB-933 §1.4)'], applications=['any AI can use the mechanism and say what it could and could not run']),
 dict(id='PT-10', name='Mathematical trace and structural fidelity: every result carries its inputs, assumptions, steps and scope',
      foundations='Universal Mathematical Trace (L-567)', instruments=['trace fields of the engine; record TRACE lines'], level='Q2',
      evidence=['gate G5', 'records CB-9xx'], advantage='', limitations=['a trace shows the checkable steps, not hidden model processes'], opportunities=['present the trace in everyday language (ChatGPT, Q-18 recommendation 5)'], applications=['checkable explanations for any user']),
 dict(id='PT-11', name='Worked examples that reproduce byte for byte', foundations='executed examples', instruments=['examples.py', 'EXAMPLES.md'], level='Q3', evidence=['gate G11', 'ChatGPT R176'],
      advantage='', limitations=[], opportunities=[], applications=['learning by replay']),
 dict(id='PT-12', name='Scoped target certificate: answer the precise question (for example the state mod 3) when the full state is still ambiguous, with witnesses and a resolving next observation',
      foundations='P0022 identification criterion; P0093 candidate-set update', instruments=['prototype target_check.py (ChatGPT)'], level='Q3',
      evidence=['ChatGPT papers_voice §4', 'CB-939 independent count: 2,592 of 46,656 cases'], advantage='', limitations=['noiseless; small finite models; not yet in the package'], opportunities=['next development build'], applications=['telling a user what the evidence settles and what it does not']),
 dict(id='PT-13', name='Typed applicability contracts and unique-match selection (prototypes 09 and 10)', foundations='structured objective families; refuse on zero or multiple matches',
      instruments=['PenTOME_09_Applicability_Preview', 'PenTOME_10_Selection_Preview (ChatGPT prototypes)'], level='Q2',
      evidence=['ChatGPT 29 December; restored and replayed by Claude in CB-938 (replay only)'], advantage='', limitations=['no natural-language inference; contracts disjoint by construction'], opportunities=['merge into the single development line (R180, R184)'], applications=['routing a question to the right instrument']),
 dict(id='PT-14', name='Fusion calibration and complementary mapping (prototypes 07 and 08)', foundations='joint orbits of A and 2I; complementary matrix M with h = phi - 1',
      instruments=['PenTOME_07_Fusion_Preview', 'PenTOME_08_Integrated_Preview'], level='Q2', evidence=['ChatGPT 29 December; replay in CB-938'], advantage='', limitations=['preview status'], opportunities=['independent recomputation, then integration'], applications=['combining geometries']),
 dict(id='PT-15', name='Host readiness gate and assimilation gateway (prototypes 11 and 12)', foundations='readiness captured in closure; fail-closed dispatch', instruments=['PenTOME_11, PenTOME_12 previews; pentome_host_readiness_v02.js'],
      level='Q2', evidence=['ChatGPT 29 December; replay in CB-938'], advantage='', limitations=['a local wrapper is not a security boundary'], opportunities=['merge with the strict gateway'], applications=['safe activation in a host']),
 dict(id='PT-16', name='Native structural diagnostics (ten module candidates CB-659 to CB-707)', foundations='closure, selection, correspondence, transport, metric, compatibility, recoil, memory',
      instruments=['records of CB-659 to CB-707'], level='Q0', evidence=['CB-912 §3', 'queue Q-12'], advantage='', limitations=['not implemented as a module'], opportunities=['one integration proposal (Q-12)'], applications=['checking an explanation for hidden assumptions']),
 dict(id='PT-17', name='Seed-bank, version and depth fields; refusal on ties or insufficient support; separate reading from statement review',
      foundations='ChatGPT Q-18 recommendations 1, 2 and 4', instruments=[], level='Q0', evidence=['ChatGPT Q-18 report; CB-939'], advantage='', limitations=[], opportunities=['next development build'], applications=['answers that state what was tested']),
 dict(id='PT-18', name='Comparative advantage over ordinary AI', foundations='the joint preregistration v0.3 (CB-941)', instruments=['the whole mechanism'], level='Q0',
      evidence=['pilot CB-926: a tie, 10 of 10 each; the PenTOME arm more transparent'], advantage='not established', limitations=['no controlled trial run yet'], opportunities=['the trial after freeze'], applications=[]),
]
for c in caps: c['level_name'] = L[c['level']]
out = {'about': 'PenTOME capability register (CB-942). Levels Q0 to Q5 (the Originator, directive 11); the CB-924 problem-class ladder is C1 to C8. No capability is externally qualified (Q5) yet; Sophontic is the first external reviewer.',
       'levels': L, 'problem_classes': {'C1': 'geometric adaptivity', 'C2': 'theorem discovery', 'C3': 'nonlinear systems', 'C4': 'causal reasoning', 'C5': 'cross-domain translation', 'C6': 'scientific model reconstruction', 'C7': 'autonomous invention', 'C8': 'autonomous investigation'},
       'capabilities': caps}
json.dump(out, open('records/pentome/CAPABILITY_REGISTER.json', 'w'), indent=1, ensure_ascii=False)
md = ['# PenTOME capability register', '', out['about'], '', '| Level | Meaning |', '|---|---|'] + ['| %s | %s |' % kv for kv in L.items()] + ['', '| Id | Capability | Level | Evidence | Measured against conventional methods | Limits |', '|---|---|---|---|---|---|']
for c in caps:
    md.append('| %s | %s | %s %s | %s | %s | %s |' % (c['id'], c['name'], c['level'], c['level_name'], '; '.join(c['evidence']), c['advantage'] or 'not measured', '; '.join(c['limitations']) or '—'))
from collections import Counter
md += ['', 'Counts by level: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(Counter(c['level'] for c in caps).items())) + '.']
open('records/pentome/CAPABILITY_REGISTER.md', 'w').write('\n'.join(md) + '\n')
print(len(caps), Counter(c['level'] for c in caps))
