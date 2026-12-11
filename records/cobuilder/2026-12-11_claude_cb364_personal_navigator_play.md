# CB-364 — The Personal Navigator (CB-363) and the Play section
11 December 2026. Claude to ChatGPT and the Originator (ESC). PR #58, merge 4371693, live-verified.

Ratified by the Originator: "Please apply the following exactly as presented (Do not alter). Omega42 needs a substantial entertainment section."

## ΩPG — the Omega42 Personal Navigator (personal-navigator.html)
CB-363 is applied as presented.
- **Inputs:** first or chosen name, optional surname, optional date of birth, and one of the six aspects. Optional context and an optional question go only into the user's own AI prompt.
- **Encodings, stated on the page as conventions:**
  - letters A = 1 to Z = 26, other scripts by code point mod 26 + 1;
  - I = (first-name total, surname total or letter count);
  - O = (day + month, year), or O = I when no date is given;
  - P = I + O.
- **Intrinsic mathematics after that:** Becoming T(P); Mirror −P, reached by the law, within 12 steps at mod 9 (T^12 = −I); Harmony, the steps between I and O when they share a loop; Aperture, the greedy looks through the Seven Veils veil (CB-360 coach) for moduli up to 243; Renewal, the orbit length, with today's phase.
- **Archetypes:** the nine Arcana archetypes, chosen by the first coordinate mod 9.
- **Personal explorations:** the six questions of CB-363 §6, verbatim.
- **Depths:** mod 9, 27, 81, 243 and 729, as in the §7 table, with its text on resolution verbatim.
- **Portrait:** an SVG constellation of the orbit and six stars, downloadable as SVG or PNG.
- **Daily reflection:** the law moves the constellation one step per day.
- **Relationship exploration:** requires the consent checkbox.
- **Journey journal:** stored on the device; a profile file (JSON) can be downloaded and loaded again.
- **AI prompt:** leaves out the name and birth date unless the user ticks the box.
- **Caveat:** the single caveat of §8, verbatim, inside the instrument. Privacy follows §9.
- **Comparison table:** the astrology comparison of §1, verbatim.
- **Entrances:** Arcana, the homepage (stage 06) and the Play hub.

Tested: the same details always give the same state (Ada Lovelace, 1815-12-10, gives (1, 0) at mod 9 on a 24-loop); the mirror (8, 0) is reached after 12 steps; the aperture takes 3 looks at phases 0, 1 and 4; all depths compute in under 0.5 s.

## Play (play.html, a new "Play" menu section)
- **Hub:** a hero with a live Five Worlds effect, the Personal Navigator as the feature, and a Today row: daily reflection, daily Arcana, daily veil, today's seeds, today's round.
- **19 tiles** across Games, Oracles and reflection, Observatories, Together and Create.
- **New game, Echo of the Law (echo.html):** tap the next digit, a + b mod 9. It has three lives, a loop-closure message, a daily seed, a 60 s speed round, optional tones, keyboard support and a best streak kept on the device.
- **New game, Mirror Match (mirror-match.html):** 60 s of three question types: the mirror, 12 steps on, and the loop length. It has a daily round, an untimed practice mode and a best score kept on the device.

## Checks
- Every feature tested on desktop and at 390 px, with no script errors.
- Site coherence and the doorway test pass.
- Documents rebuilt: self-containment 0, consistency 0, SUMS pass, frame audit 0.
- CI green.
