"""CB-153(B): the dictionary n3 study (Claude, 7 December 2026). A measured study, not a proposal: how many stored
strikes a dictionary-based syllable count would re-address, against the Part 1.11 vowel-group count the canonical
script uses. Nothing here changes the script, a coordinate or a record.

The dictionary is the CMU Pronouncing Dictionary as supplied by the Originator (cmudict 1.1.3, 135,166 lines;
cmudict.dict SHA-256 81917843c7f44ce2b094ac63873c2c7a4cf802040792c455ba3ca406891c3d22; BSD-style licence, Carnegie
Mellon University 1993-2015). It is NOT committed to the repository: every repository file is embedded in the release
documents (L-493), and its licence and its size argue against it. The study refuses any other file.

Dictionary syllables of a word = the vowel phonemes (those carrying a stress digit) of its FIRST pronunciation.
A word the dictionary lacks keeps its vowel-group count (the rule as fallback, as option (B) proposed).
Corpus: every distinct QUESTION VERBATIM of the sealed instances (records/instances) and the 120 questions of
records/linguistics/study_corpus.txt.
Run: python3 records/linguistics/dictionary_n3_study.py --dict /path/to/cmudict.dict [--write]
"""
import glob
import hashlib
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import canonical_reference as cr  # noqa: E402

SHA = "81917843c7f44ce2b094ac63873c2c7a4cf802040792c455ba3ca406891c3d22"
OUT = os.path.join(ROOT, "records", "linguistics", "dictionary_n3_study.txt")


def load(path):
    data = open(path, "rb").read()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise SystemExit("refused: not the pinned cmudict 1.1.3 file (SHA-256 differs)")
    first, alls = {}, {}
    for line in data.decode("latin-1").splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        head, *ph = line.split()
        word = re.sub(r"\(\d+\)$", "", head).lower()
        syl = sum(1 for p in ph if p[-1].isdigit())
        first.setdefault(word, syl)
        alls.setdefault(word, set()).add(syl)
    return first, alls


def corpus():
    qs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "records", "instances", "*.txt"))):
        for line in open(f, encoding="utf-8"):
            if line.startswith("QUESTION VERBATIM:"):
                qs.append(line.split(":", 1)[1].strip())
    qs += [l.strip() for l in open(os.path.join(ROOT, "records", "linguistics", "study_corpus.txt"), encoding="utf-8") if l.strip()]
    seen, out = set(), []
    for q in qs:
        if q and q not in seen:
            seen.add(q); out.append(q)
    return out


def main():
    if "--dict" not in sys.argv:
        raise SystemExit(__doc__)
    first, alls = load(sys.argv[sys.argv.index("--dict") + 1])
    L = ["CB-153(B) DICTIONARY n3 STUDY | cmudict 1.1.3 | SHA-256 " + SHA, ""]

    # word level: every alphabetic headword
    words = [w for w in first if re.fullmatch(r"[a-z]+", w)]
    agree = sum(cr.count_syllables(w) == first[w] for w in words)
    anyp = sum(cr.count_syllables(w) in alls[w] for w in words)
    diff = Counter(cr.count_syllables(w) - first[w] for w in words)
    L.append("WORDS: %d alphabetic headwords; the vowel-group count equals the first pronunciation's syllables for %d (%.4f),"
             % (len(words), agree, agree / len(words)))
    L.append("       and equals some listed pronunciation for %d (%.4f)" % (anyp, anyp / len(words)))
    L.append("       vowel groups minus syllables: " + ", ".join("%+d: %d" % (k, v) for k, v in sorted(diff.items())))

    # question level: re-addressing
    qs = corpus()
    moved, unknown, tok, tok_agree, changed_n3 = [], Counter(), 0, 0, 0
    for q in qs:
        cw = cr.extract_content_words(cr.spnp(q))
        n1, n2, n3 = cr.compute_encodings(cw)
        d3 = 0
        for w in cw:
            key = cr.letters_only(w).lower()
            tok += 1
            if key in first:
                d3 += first[key]
                tok_agree += first[key] == cr.count_syllables(w)
            else:
                d3 += cr.count_syllables(w); unknown[key] += 1
        changed_n3 += d3 != n3
        a_rule = cr.determine_anchor(n1, n2, n3)[0]
        a_dict = cr.determine_anchor(n1, n2, d3)[0]
        if a_rule != a_dict:
            moved.append((q, (n1, n2, n3), d3, a_rule, a_dict))
    L.append("")
    L.append("QUESTIONS: %d distinct stored strikes (sealed instances and the study corpus)" % len(qs))
    L.append("  content-word tokens %d; dictionary agrees with the vowel-group count on %d (%.4f); %d tokens not in the dictionary"
             % (tok, tok_agree, tok_agree / tok, sum(unknown.values())))
    L.append("  n3 changes in %d questions (%.3f); the ANCHOR moves in %d (%.3f): these strikes would be re-addressed"
             % (changed_n3, changed_n3 / len(qs), len(moved), len(moved) / len(qs)))
    L.append("  (the pre-study estimate was 15-20%; an anchor moves only where r3 decides the vote, Core M332)")
    L.append("")
    L.append("RE-ADDRESSED STRIKES (rule anchor -> dictionary anchor):")
    for q, n, d3, a, b in moved:
        L.append("  P%s -> P%s | n = %s, dictionary n3 = %d | %s" % (a, b, n, d3, q[:110]))
    L.append("")
    L.append("Most frequent content words absent from the dictionary: " + ", ".join("%s (%d)" % kv for kv in unknown.most_common(12)))
    L.append("Reading: a measured study only. Adopting a dictionary count would re-address the strikes listed, pin a dictionary of")
    L.append("North American pronunciations into the coordinate, and need a fallback for every absent word; the decision is the Originator's.")
    text = "\n".join(L) + "\n"
    print(text)
    if "--write" in sys.argv:
        open(OUT, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
