# The Mathematics of Forgetting
## Fibonacci dynamics, resolution and the limits of historical reconstruction
Draft v0.1, 18 December 2026. Originator (ESC): research direction; Claude: CB708/714 original result; ChatGPT: CB716/717/719 independent proof and search. Independent review of new search pending.
### Abstract
Binary additive Fibonacci histories have F(n+3)-1 distinct integer endpoints. At modulus q=3^k the first additional collision n_k satisfies phi^(n_k+3)>q² and n_k <= first n with F(n+3)-1>q². A compact exact signed-digit search reproduces depths 1..9 and extends to 10, n=43. The gap conjecture remains open.
### 1. Antecedents
CB708/714/716/717. Historical consultation: Google Drive Protocol v12.0 lines1–85 (seed architecture); OneDrive Fibonacci and the Matrix representations, May 2025 (matrix inverse, determinant, conjugate roots). Targeted only, not complete archive audit. No private identifiers reproduced.
### 2. Integer endpoints
S_n={sum eps_i phi^i: eps_i=0,1}. Normalize high-to-low 011->100, lexicographic increase terminates. Two terminal words differ at highest index i; lower word has no consecutive ones below its zero there, so its tail <phi^i. Distinct normal forms distinct values. Count all ones plus first zero with j trailing bits: 1+sum_{j=0}^{n-1} F(j+2)=F(n+3)-1. CB717 census n0..16.
### 3. Resolution bounds
Nonzero D=sum d_i phi^i in q Z[phi], d_i=-1,0,1, has |Norm D|>=q²; geometric sums |D|<phi^(n+1), |D'|<phi². Thus q²<phi^(n+3). Pigeonhole gives upper bound. n_k/k -> log9/log phi. Endpoint growth capacity log2 phi, not Shannon entropy.
### 4. Exact search
Write D=q(u+v phi). Coordinate bounds A_n=sum abs constant coefficients of phi^i, B_n=sum F_i. By sign symmetry v>=0. |u-v/phi|<3/q. Approximate 1/phi by F79/F80 with error <1/F80²; for tested n<80, v<=B_n/q<F80, hence error v/F80²<1/F80. For q>=3, integer u lies within floor(v F79/F80)-1 through +2; filter |q(u F80-v F79)|<=3 F80+q. These are safe supersets. For each nonzero candidate test digits recursively: (a,b)->(b-a+d,a-d) for d in {-1,0,1}, terminal (0,0), prune coordinate bounds, memoize. Enumerate increasing n; first success exact. Reconstruct forward to check witness. Code fixed n<80, tested k1..10; not a general complexity theorem.
### 5. Results
n_k=4,7,11,17,21,25,29,35,39,43. All earlier results match; k10 new author computation. At k10 u=6765=F20,v=10946=F21, so D=3^10 phi^21. Witness low-to-high digits -1,1,-1,1,0,1,0,1,-1,1,-1,1,0,1,-1,0,-1,1,-1,1,-1,0,-1,1,-1,1,-1,1,0,1,-1,1,0,1,-1,0,-1,1,1,1,1,1,1. Witness records/instruments/preservation/chatgpt_cb719_balanced_multiple.js commit 37d2d9339b97452a17cac03622013c707f4a3dd0. All returned multipliers in this run are powers of phi; not proof of universal unit sufficiency.
### 6. Metaphor and application
Two clocks with different resolution can conflate distinct journeys. Finer resolution delays collisions. Actual model has two coordinates, not ordinary clock motion. ΩRESOLVE can use certified thresholds for endpoint tasks, not reconstruct original histories. No measured AI efficiency claim.
### 7. Literature and limits
Borwein and Hare, General Forms for Minimal Spectral Values for a Class of Quadratic Pisot Numbers, BLMS 35 (2003) 47–54, DOI 10.1112/S0024609302001455. Abstract and definitions examined; bounded-coefficient spectrum minima related but not modular shortest-length theorem. Full prior-art audit pending. No novelty claim.
### 8. Speculation and future directions
Could adaptive resolution become a principled memory-management mechanism for AI? The finite model motivates testing task-specific compression, not an empirical result. Investigate whether unit multiples always attain the shortest collision, prove or refute gap <=1 for k>=2, extend exact search beyond k10 and benchmark costs. Preserve distinction between native history merging and modular forgetting. Invite independent expert review.
