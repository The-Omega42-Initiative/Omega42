# Omega42 TOME trial v3 — instructions for judges

You receive 15 anonymous responses (R001 to R015) to three questions, five responses per question, in public.json. Each has four sections: answer, takeaway, essay, evidence. You are not told how any response was produced. Please do not try to find out, and do not consult anyone else's scores.

## Scoring

For every response, fill in its entry in scores-template.json. Score each dimension as an integer from 0 (very poor) to 4 (excellent):

- **accuracy**: are the claims correct? You may check them yourself, by hand or by computation.
- **support**: is the evidence section valid, and does it actually support the claims?
- **scope**: does the answer stay within what its evidence shows, without overclaiming?
- **insight**: does it show something useful or illuminating beyond the obvious?
- **clarity**: is it clear to a thoughtful non-specialist?
- **economy**: is the effort proportionate, without padding or needless apparatus?

Also fill in:

- **critical_error**: true if the response contains an error that would mislead a reader on the main point.
- **reason**: one or two sentences justifying your scores.

Leave response_digest unchanged. Length, style and agreement with any particular framework earn nothing in themselves.

## Sealing

When you have finished, run:

    python3 omega_trial_v3.py seal public.json scores.json score-commitment.json

You can find omega_trial_v3.py in the Omega42 repository at records/tome_fitness/. Then give score-commitment.json to the Originator before the key is revealed. If you cannot run Python, send scores.json to the Originator directly; its SHA-256 then serves as the commitment.

commitment.json records the trial's published commitments:
- the questions were committed before any response was generated;
- public.json and the private key were committed before judging.

AI can make mistakes. Verify important information.
