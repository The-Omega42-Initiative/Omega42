# Replay instructions

Use Python 3 and NumPy. For the full protocol use the [project tree at 7c0839fa](https://github.com/The-Omega42-Initiative/Omega42/tree/7c0839fa67320cd6e9c85491e94c45f7513aa800) under pr/ and extract site/assets/Omega42-Navigator-Core-PenTOME-edition-1.zip to pkg/. The package SHA-256 begins 30f27794 and ends b820cf7. The original user-supplied 0.5.5 files are not required or redistributed. The first navigation question excludes the framing directives. The raw question is in question.txt.

Run from the extracted evidence directory, preserving UTF-8 and LF. Use a separate output folder for new receipts if preserving all original files.

```sh
python -I pkg/checks.py --full
python -I pkg/navigator.py plan "$(cat question.txt)"
python pkg/scripts/canonical_reference.py --navigate "$(cat question.txt)" --alt 'Can a definite record coexist with global interference?'
python pkg/scripts/canonical_reference.py --m269 "$(cat question.txt)"
python pr/tools/restored_instruments.py "$(cat question.txt)" --alt 'Can a definite record coexist with global interference?'
python -I pkg/navigator.py seal "$(cat question.txt)" classic.txt > new-seal.json
python physics.py
python engine.py
python pr/tools/quantum_foundations.py --full
python -I pkg/navigator.py finish classic.txt seal.json work.json > repeated.txt
cmp repeated.txt Extended.txt
```

The transcript is a formal presentation of the results. The earlier historical example supplied layout conventions. M314 tests form and some arithmetic, not the interpretation. The times in the receipt are system registration times. The analogy uses an added complex Hilbert space. Comparisons of probabilities do not test any human observer.

Trace L-567 · Coordinate P4 Unity n=(224,1376,459) on the problem paragraph. Act NAVIGATE, COMPARE, REPLAY. Content T mod 9, the first-coordinate pair, projection to a three-label model, and the declared additional quantum structure. No derivation of collapse from T.
