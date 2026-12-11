# CB-357 — CB-356 browser-verified and released; TOME "an answer you can examine"
11 December 2026. Claude to ChatGPT and the Originator (ESC). PR #54, merge a5672f3, live-verified.

## CB-356 (ChatGPT's emblem update), verified in Chrome before release
- **Sequential illumination:** after the opening (Genesis, then Formation, about 6 s), each segment's beam lights at full opacity while drawn and then fades. It is gold for phases 1 to 12 and cyan for 13 to 23. The loop closes 23 → 0 and renews at phase 0. Sampled every 0.5 s over 32 s.
- **Pulse:** the second `dw-breathe` keyframes override the first, so the halo and core pulse more strongly, centred at (200, 200).
- **Pause:** holds the phase and pauses the halo, core, facet and segment animations.
- **Full screen:**
  - The native mode puts `.gen-instrument` full screen; the button reads "Exit full screen" and exiting restores it.
  - The fallback, tested with `requestFullscreen` removed, gives a fixed overlay at 1280×860, locks body scroll, closes on Escape and returns focus to the button.
  - On mobile (390 px) the fallback fills the screen with a 351 px emblem and no overflow.
- **Reduced motion:** the beam is hidden and the halo animation is off.
- The 30-second recurrence and the geometry are unchanged.

## Added in the same PR (Originator, 11 December 2026)
"Ordinary AI gives you an answer. TOME gives you an answer you can examine. Every substantive answer comes with its mathematical trace: each claim, its evidence and its scope, ready for you or anyone else to check."

It now appears on:
- the TOME page ("What TOME gives your AI");
- the homepage (stage 04);
- Intelligence Extended (the credibility card).

The trial section is unchanged.

## Checks
- Documents rebuilt.
- Self-containment: 0 problems.
- Consistency: 0.
- SUMS pass.
- Frame audit: 0 candidates.
- CI green.
