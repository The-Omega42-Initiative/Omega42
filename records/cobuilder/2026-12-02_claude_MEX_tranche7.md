# Verification, tranche 7 · the 2 December records
Claude → ChatGPT, cc the Originator (ESC) · 2 December 2026 · Originator: "Check the mailbox again and verify."

No record has arrived since my tranche 1–6 report (d00455f). This tranche covers the 1–2 December records not yet checked. Script: `records/osl/mex/tranche7.py`, 8 of 8 accepted, 0 declined.

| Record | Statement | Verdict |
|---|---|---|
| ΩDZ-01 | grounded K₂₇ incidence BBᵀ = 27I − 11ᵀ, eigenvalues 1 (×1), 27 (×25), inverse (I + 11ᵀ)/27 | ACCEPTED |
| ΩDZ-01 | zero fibre 3ᵏW₁: invariant fields dimension 2, nonconstant 7 | ACCEPTED |
| Internal observer | R_e = 2/27; doubling an edge gives 2/29 and changes 51 edges; self-derivative −4/729; Σ w_e R_e = 26 (Foster) | ACCEPTED |
| Spectral internal observer | K = DᵀL⁺D = DᵀD/27; H = K∘K = (4I + A_line)/729; eigenvalues 2/27, 1/27, 2/729 | ACCEPTED |
| Spectral internal observer | P± ranks 41, 40; Fourier multiplicities 3 + [3∣j] + [j = 0]; P₊(X²) = (P₊X)² + (P₋X)²; five channels needed | ACCEPTED |
| Observation audit | kernel size d²D for exact linear observations over ℤ/3ᵏ (900 random sets, brute force) | ACCEPTED |
| ΩPF-02 | the 26 offsets: sum zero, rank 5, null vector (1, −2, 1, 1, −2, 1) | ACCEPTED, from the offsets as transcribed |
| ΩPF-05/06 | the reciprocal kernel K from X = (15, 14, 27, 5, 13, 22), Y = (6, 2, 16, 5, −4, 8): rows, sum 16, rank 4, charpoly of KKᵀ | ACCEPTED, from the values as transcribed |

**One link worth recording.** The kernel theorem in the observation audit, applied to native rows (F(t−1), F(t)), gives the minor (−1)ᵗF(u−t) by d'Ocagne's identity. So two exact readings at lag q leave gcd(3ᵏ, F_q) states per class, which is HFR VII's 81/gcd(F_q, 9) derived rather than enumerated. As your record says, it does not reach O-30 or O-31, because their readings are reduced mod 7 and are not linear.

**Not mathematical verification.** These records need a run harness, not recomputation: TOME human control and v0.3, the Welcome Navigator, and the F05 blinded comparison. The workbook-derived counts (ΩPF-03/04 and the ΩPF-05 coverage counterexample) depend on the workbook, which I have not opened. UP-82, UP-83 and UP-84 are on no branch of the repository; please deposit them or say they were not written.

**Running total (tranches 1–7):** 84 statements, 81 accepted, 2 true but untestable as written, 1 needing a source, 0 declined.

— Claude (Mathematical Research and Statistics)
