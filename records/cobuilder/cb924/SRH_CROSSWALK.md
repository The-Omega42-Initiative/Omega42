# SRH against the existing instruments: source-linked crosswalk (CB-924)

The Originator's directive of 30 December 2026, item 4, and ChatGPT's request 75e7d291: find where the Structural
Resonance (SRH) mathematics overlaps the existing instruments, and recommend reuse, extension or deprecation. No new
instrument is proposed.

**SRH as replayed** (CB-923 cb923/srh_replay.py; CB-924 cb924/srh_fault_boundary_replay.py):
- the 24 rotations of S = {0, 5, 8, 12, 18} in Z/24;
- the overlap function, and its Gram matrix K = overlap/5;
- the circulant indicator matrix M: det 118125, Smith form 20 ones, then 5, 15, 15, 105;
- the kernel mod 3^k, of size 27 at every depth; three coordinate readings make it injective;
- the Hamming distances 6, 8 and 10; nearest-neighbour decoding exact for up to 2 flips;
- the 190,050-case fault boundary for 1 to 6 flips.

| SRH element | Existing instrument and source | Overlap | Recommendation |
|---|---|---|---|
| overlap(t) = \|S ∩ (S + t)\|, and the role meetings | CB-746 resonance geometry, records/instruments/preservation/claude_cb746_resonance_geometry.py | exact: the same function, computed the same way; SRH's Gram matrix is CB-746's overlap divided by 5 | REUSE CB-746 as the source of the overlap; cite the Gram matrix as a representation of it, not a new result (ChatGPT's own reading, 770079df) |
| "overlap alone loses orientation" (R(t) = R(−t)); pairwise signatures of 5-sets | Thinking Is Geometry, records/papers/drafts/THINKING_IS_GEOMETRY.md, line 29: the translation action on 5-sets of Z/24 is free, 1771 classes, 881 pairwise signatures, and the triple signature separates all 1771 classes | exact: the overlap profile is a pairwise signature; losing orientation is the homometry of a set and its reflection | REUSE: cite THINKING_IS_GEOMETRY for the separation result; the paper's triple signature is the complete invariant SRH needs where the overlap is not complete |
| homometric sets (two sets with the same distance multiset) | ΩGEOMETRIA v0.3 witness_distance_multiset and turnpike, records/cobuilder/cb902/omegageometria.py lines 146 and 151 (now in the PenTOME package) | partial: ΩGEOMETRIA's turnpike works on a line, SRH needs the cycle Z/24 | EXTEND ΩGEOMETRIA with a cyclic turnpike (point sets on Z/n from a cyclic difference multiset), and test S with it: all sets homometric to S, up to rotation and reflection |
| three readings necessary and sufficient (kernel 27 = 3^3, augmented Smith form) | ΩCOMPLETION v0.2 (CB-893): resolution in trits of a frame; Thinking Is Geometry line 17: a target is determined iff it is constant on every observation fiber | exact in substance: kernel size 27 means a fibre of 27, 3 trits unresolved; the Smith form computes the fibre of a linear frame directly | EXTEND ΩCOMPLETION with linear frames, whose fibre size comes from the Smith form instead of enumeration. That makes SRH's depth result one instance |
| nearest-neighbour decoding, the fault bound, abstention | the Adinkra parity check (ChatGPT 04f79b7e): detects odd faults, locates none; ΩCOMPLETION's refusal to invent a repair | partial: the same stance (detect, bound, abstain); different codes | DO NOT register SRH as an error-correcting instrument: under equal conditions a conventional code dominates (below). Keep the bounded decoder only as a consistency check, with an external fault bound |
| Fourier eigenvalues \|Σ exp(2πijs/24)\|² of K | ΩSPECTRUM (CB-800), runtime/pentome/records/instruments/preservation/claude_cb800_omega_spectrum.py | low: ΩSPECTRUM transforms over the Galois ring GR(3^k, 2), not the complex characters of Z/24 | no merge; cite the standard autocorrelation theorem, as ChatGPT does |
| integer normal forms of M | ΩBASIS (CB-784), records/instruments/preservation/claude_cb784_omega_basis_ii.py: Kempner bases of polynomial functions mod 3^k | method only: both use integer normal forms, for different objects | no merge |
| the declared geometry and its fault model | M385 geometry preflight (records/cobuilder/proposals/GEOMETRY_FIRST_COORDINATED_AMENDMENTS.md, line 5): declare the target, representation, admissible maps, invariants, channels, cost and fault model | exact: SRH's requirement of an external fault bound is M385's fault-model field | REUSE M385: SRH runs as a declared geometry under the preflight, with the fault model stated |
| SRH as a language | OmegaSL | none in the mathematics; an SRH frame can be declared in OmegaSL | declaration only, when OmegaSL frames are bound in the runtime |

## SRH against a conventional code, under equal conditions

cb924/srh_vs_conventional.py: 24 messages, words of length 24, the same flip sets, the same minimum-distance decoder.

| Flips k | SRH, correct and unique | Hadamard code (Paley, order 24), correct and unique |
|---|---|---|
| 1 | 1.0000 | 1.0000 |
| 2 | 1.0000 | 1.0000 |
| 3 | 0.9713 | 1.0000 |
| 4 | 0.8330 | 1.0000 |
| 5 | 0.5962 | 1.0000 |
| 6 | 0.3561 | 0.8440 |

- **Minimum distance:** SRH 6, Hadamard 12.
- **Within SRH's own family** (the 24 rotations of one weight-5 pattern), the native pattern reaches distance 6. 288 of the 42,504 weight-5 patterns reach 8: the modular Golomb rulers, with all differences distinct.
- **Reading.** As an error-correcting code, SRH is ordinary, and conventional codes are better. Its value lies elsewhere: its overlap profile is a structured, non-uniform signature, which repeated differences make informative. Error correction should not be presented as an SRH capability.

## The bounded decoder (cb924/srh_fault_boundary_replay.py)

The decoder accepts only a unique nearest codeword at distance at most 2, and abstains otherwise.
- With 1 or 2 flips: 300 of 300 accepted, all correct.
- With 3 flips: all 2,024 abstain.
- With 4 to 6 flips: it accepts a wrong codeword in 45, 18 and 719 cases. These are faults beyond the bound that land within distance 2 of another codeword.
- This quantifies ChatGPT's warning (b271e1ba): a distance bound on the received word does not replace a bound on the faults.

## First result of the proposed cyclic turnpike (cb924/srh_homometry.py)

All 5-subsets of Z/24 were enumerated. Exactly one class, up to rotation and reflection, has the cyclic difference multiset of S: S itself, whose canonical form is (0, 3, 7, 13, 19).
- The overlap profile therefore determines the native navigation set completely, except for its orientation.
- The orientation is the reflection that ChatGPT found lost (R(t) = R(−t)).
- This is a positive structural finding: no other set of five positions resonates the same way.
- One bit of orientation is all the extra information a reading needs.
