#!/usr/bin/env python3
"""meaning_signature.py -- M382 The Meaning Signature (Core Part 3.89): a rule-based meaning signature S(q).

Promoted from records/cobuilder/omega_meaning_signature.py (CB-162, ratified by the Originator on 6 December 2026;
integrated as CB-182); the computation is unchanged.

The coordinate C(q) reads three counts and so cannot see negation, quantity, modality or word order (F-28; Core
Part 1.9, L-510). S(q) is a deterministic lexical signature of exactly those features, read from the canonically
normalized text (the typographic fold, contractions and possessives of SPNP), so that typing never changes it:

    QTYPE     the question word that opens the question (what, why, how, ...), YES-NO for an auxiliary opening, or STATEMENT
    POLARITY  NEG if the count of negators is odd, else POS
    QUANTITY  the quantifier classes present: UNIVERSAL, EXISTENTIAL, NONE
    MODALITY  the modal classes present: POSSIBILITY, NECESSITY, PREDICTION
    OPS       the operators (NEG, quantifier and modal classes) in the order written, so that scope is kept:
              "not all" (OPS NEG > UNIVERSAL) is told from "all ... not" (UNIVERSAL > NEG); added on ChatGPT's review
    ORDER     the content words in the order written (the direction C cannot read, L-510)

S is supplementary: it never changes C, the domain of record or any finding, and it decides no admission (L-424).
It is lexical, not semantic: synonyms and paraphrases are NOT unified, and the selftest records that as a known
limit rather than hiding it.

    python3 tools/meaning_signature.py "QUESTION"
    python3 tools/meaning_signature.py --selftest
    python3 tools/meaning_signature.py --study     # collisions of C and of S on the study corpus
Standard library only.
"""
import os, sys
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import canonical_reference as cr  # noqa: E402

QWORDS = {"what", "why", "how", "who", "whom", "whose", "where", "when", "which"}
AUX = {"is", "are", "was", "were", "am", "be", "do", "does", "did", "has", "have", "had", "can", "could", "may",
       "might", "must", "shall", "should", "will", "would"}
NEGATORS = {"not", "no", "nor", "never", "none", "nothing", "nobody", "neither", "nowhere"}
QUANT = {"UNIVERSAL": {"all", "every", "each", "always", "everything", "everyone"},
         "EXISTENTIAL": {"some", "any", "sometimes", "something", "someone", "anything"},
         "NONE": {"no", "none", "nothing", "nobody", "never"}}
MODAL = {"POSSIBILITY": {"can", "could", "may", "might"},
         "NECESSITY": {"must", "shall", "should", "ought", "need"},
         "PREDICTION": {"will", "would"}}


def tokens(q):
    return [w.lower() for w in cr.extract_words(cr.spnp(q))]


def signature(q):
    t = tokens(q)
    first = t[0] if t else ""
    qtype = first.upper() if first in QWORDS else "YES-NO" if first in AUX else "STATEMENT"
    neg = sum(1 for w in t if w in NEGATORS)
    order = tuple(w for w in t if w not in cr.CANONICAL_STOPWORDS and w not in QWORDS and w not in NEGATORS)
    ops = []
    for w in t:
        labels = (["NEG"] if w in NEGATORS else []) + [k for k, v in QUANT.items() if w in v] + [k for k, v in MODAL.items() if w in v]
        ops.extend(lab for lab in labels if not (lab == "NONE" and "NEG" in labels))   # "no" is NEG and NONE: keep NEG once
    return (qtype, "NEG" if neg % 2 else "POS",
            tuple(sorted(k for k, v in QUANT.items() if any(w in v for w in t))),
            tuple(sorted(k for k, v in MODAL.items() if any(w in v for w in t))),
            tuple(ops), order)


def coordinate(q):
    r = cr.navigate(q)
    return (r["n1"], r["n2"], r["n3"], r["anchor"])


def show(q):
    s = signature(q)
    return "S = QTYPE %s | POLARITY %s | QUANTITY %s | MODALITY %s | OPS %s | ORDER %s   (C: n = %s, anchor P%d)" % (
        s[0], s[1], ",".join(s[2]) or "-", ",".join(s[3]) or "-", " > ".join(s[4]) or "-", " > ".join(s[5]) or "-", coordinate(q)[:3], coordinate(q)[3])


# minimal pairs on which C collides; S must separate every one
SEPARATE = [
    ("Is life meaningful?", "Is life not meaningful?"),                       # negation
    ("Do all people suffer?", "Do some people suffer?"),                      # quantity
    ("Do all people suffer?", "Do no people suffer?"),
    ("Can I be free?", "Must I be free?"),                                    # modality (both stopwords since CB-154)
    ("Does the mind create the world?", "Does the world create the mind?"),   # direction (L-510)
    ("Is God love?", "Is love God?"),
    ("Do not all people suffer?", "Do all people not suffer?"),             # scope of negation (ChatGPT's review)
    ("Must all people not suffer?", "Must not all people suffer?"),           # scope of negation over a quantifier, under a modal
]
# one meaning, different typing or contraction; S must agree on every one
INVARIANT = [
    ("Why don't we dream?", "Why don’t we dream?"),
    ("Why don't we dream?", "Why do not we dream?"),
    ("Isn't life meaningful?", "Is life not meaningful?"),
    ("What is NAIVE realism?", "What is naïve realism?"),
    ("Who was Godel?", "Who was Gödel?"),
]
# paraphrases a human reads as one question; a lexical S is expected NOT to unify them (a known limit, recorded)
PARAPHRASE = [
    ("What is love?", "What does love mean?"),
    ("Why do we suffer?", "What is the reason for our suffering?"),
    ("Is the universe infinite?", "Does the universe have no end?"),
]


def selftest():
    checks = []
    for a, b in SEPARATE:
        checks.append(("C collides, S separates: %r | %r" % (a, b), coordinate(a) == coordinate(b) and signature(a) != signature(b)))
    for a, b in INVARIANT:
        checks.append(("S invariant: %r | %r" % (a, b), signature(a) == signature(b)))
    # negative control: two different questions that happen to share C must still be told apart by S
    checks.append(("negative control: S is not constant", len({signature(q) for q, _ in SEPARATE}) > 1))
    for label, ok in checks:
        print("%-100s %s" % (label[:100], "PASS" if ok else "FAIL"))
    unified = sum(signature(a) == signature(b) for a, b in PARAPHRASE)
    print("KNOWN LIMIT (recorded, not a failure): paraphrases unified %d of %d -- S is lexical, not semantic" % (unified, len(PARAPHRASE)))
    ok = all(v for _, v in checks)
    print("MEANING SIGNATURE SELFTEST: %s (%d/%d)" % ("PASS" if ok else "FAIL", sum(v for _, v in checks), len(checks)))
    return ok


def study():
    path = os.path.join(ROOT, "records", "linguistics", "study_corpus.txt")
    qs = [l.strip() for l in open(path, encoding="utf-8") if l.strip()]
    pairs = list(combinations(qs, 2))
    c_same = [(a, b) for a, b in pairs if coordinate(a)[3] == coordinate(b)[3]]
    s_same = [(a, b) for a, b in pairs if signature(a) == signature(b)]
    both = [(a, b) for a, b in c_same if signature(a) == signature(b)]
    print("STUDY CORPUS: %d questions, %d pairs" % (len(qs), len(pairs)))
    print("  pairs sharing the anchor (C):          %5d (%.1f%%)" % (len(c_same), 100 * len(c_same) / len(pairs)))
    print("  pairs sharing the meaning signature S: %5d" % len(s_same))
    print("  pairs sharing both:                    %5d" % len(both))
    for a, b in s_same:
        print("    S collision: %r | %r" % (a, b))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    if a == ["--study"]:
        study(); sys.exit(0)
    if len(a) == 1:
        print(show(a[0])); sys.exit(0)
    print(__doc__); sys.exit(2)
