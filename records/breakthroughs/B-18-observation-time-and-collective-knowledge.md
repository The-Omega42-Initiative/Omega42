# B-18: Observation over time, and collective knowledge

**Status:** exact (the probes and the collective law); computed censuses (autonomous revelation) · **Records:** CB-315, CB-316, CB-317 · **Verified by:** ChatGPT (CB-315, CB-316); Claude recounted the blind spot and the majority result and found the perspective law and the autonomous ceilings (CB-317)

## Statement

**Exploratory observation (CB-315).**
- Ten probes are available, the ten ways to split the six cells into 3 + 3.
- One probe reveals 2.9917 bits. All ten together reveal 9.4978 bits in 2,701 classes, and an adaptive strategy needs on average 4.27 probes.
- No probe separates a completion in which some hidden value occurs three or more times. Such completions number exactly 100,521.

**The perspective law (CB-317).** The number of the ten perspectives that detect a possible differentiation is set by how the hidden values repeat:

| Hidden values | Positive perspectives | Completions |
|---|---|---|
| all distinct | 10 | 60,480 |
| one repeated pair | 6 | 226,800 |
| two or three repeated pairs | 4 | 136,080 + 7,560 = 143,640 |
| a value three or more times | 0 | 100,521 |

**Collective knowledge (CB-316).**
- Observers who share one perspective know no more than one observer.
- Complementary perspectives raise the shared knowledge from 2.9917 to 9.4978 bits. Any nine of the ten perspectives reach the ceiling, and no eight do.
- **Majority and evidence.** A majority of six positives rejects exactly one third of the differentiable completions, 143,640 of 430,920, while a single verified positive is sufficient. Establishing a mathematical fact and aggregating votes are different operations.

**Autonomous revelation (CB-317).**
- **The setup.** Six cells evolve under the reciprocal native law over Z[φ]/9, switching between K3,3 and K3,3′ when the new slice sums to zero.
- **The observer** sees only the geometry and the values modulo 3. All 531,441 depth-2 completions of one shallow state are evolved together.
- **Without any external probe**, the histories become distinguishable over time, then stop:

| Seed | Bits revealed (of 19.02) | Classes | Largest class |
|---|---|---|---|
| 1 | 12.386 | 6,319 | 19,683 = 3⁹ |
| 7 | 12.680 | exactly 3⁸ = 6,561 | each exactly 81 = 3⁴ |
| 13 | 10.193 | 5,016 | — |

- **What it shows.**
  - Information grows from 0.50 bits at the first step and reaches its ceiling within about 2,000 steps.
  - Autonomous time reveals hidden depth, but only up to a ceiling set by the law and the starting state.
  - In seed 7, 8 of the 12 hidden base-3 digits are revealed and 4 stay hidden for ever.

## Recompute

verify.py (the perspective law, the blind spot and the majority third); records/instrument_library/omega_adaptive_observation_cb315.js and omega_collective_observation_cb316.js (node); claude_time_revelation_cb317.c (gcc, about 2 minutes per seed).

## Prior art

The entropy of joint observations, H(A, B) = H(A) + H(B) − I(A; B), and threshold aggregation are standard. The model-specific counts and ceilings are new to this programme.

## Interpretation (within the Fibonacci Universe premise, F-02)

Knowledge grows by changing the aperture, by combining complementary apertures, and by waiting while the world itself unfolds. Each way has a ceiling, and beyond it only a new kind of instrument helps. A minority holding valid evidence can see what a majority cannot. This is interpretation, not a derived physical result.

AI can make mistakes. Verify important information.
