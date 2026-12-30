# ΩVOICE, the editorial fidelity instrument, and the newcomer test (CB-913)

**Status:** PROPOSED. ChatGPT proposed ΩVOICE as an editorial rubric, not a mathematical result, to be qualified before adoption. The newcomer test answers the Originator's directive "Website Transformation", section 8.

## 1. ΩVOICE

**The eight dimensions,** scored 0 to 5 per page (ChatGPT's proposal):
1. affirmative expression;
2. accessibility to newcomers;
3. practical relevance;
4. inspirational quality;
5. structural fidelity;
6. mathematical accuracy;
7. evidence transparency;
8. a clear next action.

**The score.** S = (100/40) Σ vᵢ.

**The acceptance rule.** Structural fidelity, mathematical accuracy and evidence transparency are mandatory conditions, each at least 4, whatever S is. Inspiration does not compensate for inaccuracy. That is ChatGPT's condition, adopted here.

**How it is made reproducible.**
- Two scorers score each page blind to each other, one human and one AI, or two AI systems of different makers.
- Their agreement is reported (weighted κ).
- A dimension with κ below 0.6 is redefined, with anchored examples for 1, 3 and 5, before the rubric is used to decide anything.

**Machine aids, never the score.**
- `language_audit.py` gives the marked-sentence rate, which bears on dimension 1.
- `homepage_opening_check.py` and the approval receipts bear on dimension 5.
- `static_content_check.py` bears on dimensions 2 and 7.

## 2. The newcomer test

**Who.** At least ten external evaluators, people and independent AI systems, who have not seen Omega42 before. Each is given the homepage only, with ten minutes.

**The six questions** (the Originator's), each answered in the evaluator's own words:
1. What is Omega42?
2. What does Omega42 offer you?
3. How can you begin?
4. What does PenTOME do?
5. What has been mathematically established?
6. How can you take part in discovery?

**Scoring.** Each answer is scored 0, 1 or 2 against an answer key written before the test. The key is drawn from the approved texts: the opening, the Discovery Edition and the AI Portal.

**The design.**
- A crossover: half of the evaluators see the present main site, half the PR #104 preview, then each sees the other a week later.
- The measures:
  - understanding (the six scores);
  - the time to the first click on a "begin" action;
  - the share who name a correct next step.
- Each is reported per arm with its interval. A difference is called an improvement only when it holds against the arm-order effect.

**Accessibility arms**, run with the same questions:
- desktop and mobile, each with JavaScript off;
- an AI with retrieval only (no scripts);
- an AI given the pasted address (provenance U, CB-911).

**What is needed from the Originator.** Approval of the design, and access to evaluators: the Co-Builders can run the AI arms, but the human arm needs people the Originator invites.
