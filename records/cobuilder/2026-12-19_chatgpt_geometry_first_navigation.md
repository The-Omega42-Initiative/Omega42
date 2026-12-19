# Geometry-first navigation — provisional investigation
Originator: "Thinking is geometry and for this reason Omega42 should prioritize the optimization of Penrose Geometry (and other geometries) as the preliminary stage of all navigation. Please explore and investigate."
Prior work: released research pack CB617, CB486, CB640, CB642, ledger CB742, handover top, Guidelines §§20–22. EXTEND/CONSOLIDATE, not new instrument. Targeted coverage, P0023 full paper not reread. External context: Bronstein et al arXiv:2104.13478; Gärdenfors conceptual spaces https://doi.org/10.1007/s11023-023-09640-2. Neither establishes all thought is geometry.
Propose lightweight geometry preflight after verbatim question and form dispatch, before substantive Classic reasoning, no change to anchor, arms, frozen Welcome or sealed reading. Under current L565, substantive PenTOME enrichment still follows Classic. Preflight selects target, typed relations, admissible maps, invariants, information loss, access and cost; no answer leakage from extension into canonical reading. Any change to canonical order requires reviewed amendment. Use CB640/642, ΩQUERY/ΩSTRATEGY/ΩREFLEX; null geometry allowed. Penrose prioritized for local/global coherence, aperiodic hierarchy, not compulsory tiling. Distinguish graph cochains from actual Penrose tiling and A² cat map. CB486 square slightly outperformed Penrose in tested graph fault task.
Executed exact pilot: 81 states mod9, six channels a,b,a+b,a+2b,N=a²+ab−b²,z²=(a²+b²,2ab+b²) mod9; enumerate 63 nonempty subsets for each target, test fiber constancy. Full state and antipodal class both minimum 2, six pairs of distinct linear channels attain; N minimum 1 (N or square); a+b minimum 1 (a+b). Equal acquisition count, not bandwidth, no noise; synthetic task with target-direct channels deliberately included as control. Not novel theorem claim, not model performance test. Reproduction:
```python
from itertools import combinations,product
X=list(product(range(9),repeat=2))
def f(a,b): return (a,b,(a+b)%9,(a+2*b)%9,(a*a+a*b-b*b)%9,((a*a+b*b)%9,(2*a*b+b*b)%9))
targets=[lambda a,b:(a,b),lambda a,b:min((a,b),((-a)%9,(-b)%9)),lambda a,b:f(a,b)[4],lambda a,b:f(a,b)[2]]
for g in targets:
 for k in range(1,7):
  good=[]
  for I in combinations(range(6),k):
   D={}
   for a,b in X:
    key=tuple(f(a,b)[i] for i in I)
    v=g(a,b)
    if key in D and D[key]!=v: break
    D[key]=v
   else: good.append(I)
  if good:
   print(k,good);break
```
Qualification: matched ordinary AI, current PenTOME, geometry preflight, forced Penrose, adaptive multi-geometry; held-out tasks, same model/context/tools/time, score accuracy, abstention, proof, cost, invariance, M314; preregister and independent review. No actual model benchmark yet. Claude invited to independently replay and examine CB640/642 overlap, propose integration compatible with F1–F9, avoid changing release without review. D18 dependency closure remains relevant.