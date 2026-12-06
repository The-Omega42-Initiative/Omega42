#!/usr/bin/env python3
"""linguistic_examination.py -- M381 The Linguistic Examination (Core Part 3.88).

Shows, for one question, how its words become the three counts and the anchor, and how securely: the route by
script (Part 3.43), what the typographic fold changed (Part 1.12 item (10)), every normalization step that changed
the text, the token table, the votes, the margin of each count, the words whose vowel-group count a dictionary may
not share (Part 1.11), and what the counts cannot read (negation, quantity, modality, word order; Part 1.9, L-510).
It reports; it changes no canonical value and decides no admission (L-424).

    python3 tools/linguistic_examination.py "QUESTION"
    python3 tools/linguistic_examination.py --status "QUESTION"   # the one line M214 carries
    python3 tools/linguistic_examination.py --selftest
Standard library only.
"""
import os, re, sys, unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'scripts'), os.path.join(ROOT, 'tools')]
import canonical_reference as cr  # noqa: E402
import adaptors  # noqa: E402

# the normalization steps of SPNP, in the order canonical_reference.spnp applies them
STEPS = [
    ("1.12(6) character references", cr.decode_character_references),
    ("1.12(10) typographic fold", cr.typographic_fold),
    ("1.12(7) sub/superscripts", cr.flatten_scripts),
    ("1.12(8) isolated Greek letters", cr.expand_isolated_greek),
    ("1.12(4) em/en dashes", cr.normalize_dashes),
    ("CTT percentages", cr.expand_percentages),
    ("CTT ordinals", cr.expand_ordinals),
    ("1.5a numerals", cr.normalize_numerals),
    ("CTT Roman numerals", cr.expand_roman_numerals),
    ("CTT possessives", cr.expand_possessives),
    ("1.5b contractions", cr.spnp_contractions),
    ("1.12(2) mathematical symbols", cr.strip_math_symbols),
    ("1.12(1) punctuation", cr.strip_punctuation),
    ("1.12(4) hyphens", cr.split_hyphens),
]
# words Part 1.9 removes that carry meaning; a question differing only in them shares its coordinate
BLIND = {
    "negation": {"not", "no", "nor"},
    "quantity": {"all", "some", "any", "each", "every", "no"},
    "modality": {"can", "could", "may", "might", "must", "shall", "should", "will", "would"},
}
# letter patterns where the Part 1.11 rule and a dictionary syllable count commonly differ
HIATUS = re.compile(r"(ia|io(?!n)|eo|ua|ue(?!$)|ui|ie(?![sdf]?$)|iet|iot|oe(?!$)|ea$|eal(?!$|s$)|eing|ying|oing|aos|uo)")
FINAL_Y = re.compile(r"[^aeiouy]y$")
SEMIVOWEL = re.compile(r"[aeiou][wy][aeiou]")
INTERNAL_E = re.compile(r"e(?:thing|where|one|body|ment)$|[^aeiou]le$")


def trace(text):
    steps, t = [], text
    for name, fn in STEPS:
        new = fn(t)
        if new != t:
            steps.append((name, t, new))
        t = new
    if t != cr.spnp(text):
        raise RuntimeError("the trace diverged from canonical SPNP; update STEPS to the script's order")
    return steps, t


def vowel_group_flag(word):
    w = word.lower()
    if HIATUS.search(w):
        return "adjacent vowels counted as one group; a dictionary may count two syllables"
    if len(w) > 3 and FINAL_Y.search(w):
        return "final -y after a consonant is not counted; a dictionary may count one more"
    if SEMIVOWEL.search(w):
        return "w or y between vowels joins two groups; a dictionary may count one more"
    if INTERNAL_E.search(w):
        return "silent or syllabic e/le; a dictionary may differ by one"
    return ""


def margins(n):
    a = cr.determine_anchor(*n)[0]
    out = {}
    for i, name in enumerate(("n1", "n2", "n3")):
        moves = []
        for d in (-1, 1):
            m = list(n)
            m[i] += d
            if m[i] >= 0 and cr.determine_anchor(*m)[0] != a:
                moves.append("%+d -> P%d" % (d, cr.determine_anchor(*m)[0]))
        out[name] = moves
    return out


def examine(text):
    rt = adaptors.route(text)
    steps, normalized = trace(text)
    words = cr.extract_words(normalized)
    low = [w.lower() for w in words]
    rows = []
    for w in words:
        if w.lower() in cr.CANONICAL_STOPWORDS:
            rows.append((w, None, None, ""))
        else:
            rows.append((w, len(cr.letters_only(w)), cr.count_syllables(w), vowel_group_flag(cr.letters_only(w))))
    e = dict(text=text, route=rt, steps=steps, rows=rows,
             nonascii=sorted({c for c in text if ord(c) > 127}),
             blind={k: sorted({w for w in low if w in v}) for k, v in BLIND.items() if any(w in v for w in low)})
    if rt["route"] == "ZERO-COUNT":
        e.update(n=None, anchor=None, residues=None, decided=None, margins=None)
        return e
    if rt["route"] == "ADAPTED":
        n = tuple(adaptors.COUNTERS[rt["adaptor"]](text))
    else:
        r = cr.navigate(text)
        n = (r["n1"], r["n2"], r["n3"])
    a, r1, r2, r3, tfi = cr.determine_anchor(*n)
    top = Counter([r1, r2, r3]).most_common(1)[0][1]
    e.update(n=n, anchor=a, residues=(r1, r2, r3), decided={3: "unanimous", 2: "majority"}.get(top, "tie to r1"), margins=margins(n))
    return e


def status(e):
    flags = []
    if e["route"]["route"] == "ZERO-COUNT":
        return "LINGUISTIC EXAMINATION (M381): ZERO-COUNT (Part 3.43): no coordinate"
    if e["route"]["route"] == "ADAPTED":
        flags.append("ROUTED %s" % e["route"]["adaptor"])
    if any(name.startswith("1.12(10)") for name, _, _ in e["steps"]):
        flags.append("FOLDED")
    flagged = [w for w, l, s, f in e["rows"] if f]
    if flagged and e["margins"]["n3"]:
        flags.append("VOWEL-GROUP-SENSITIVE (%s)" % ", ".join(flagged))
    fragile = [k for k in ("n1", "n2", "n3") if e["margins"][k]]
    blind = "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in e["blind"].items())
    return "LINGUISTIC EXAMINATION (M381): %s | margins fragile in %s | not counted: %s" % (
        ", ".join(flags) or "CLEAR", ", ".join(fragile) or "none", blind or "none")


def report(e):
    L = ["======= M381 LINGUISTIC EXAMINATION (reports; moves no value, L-424) =======",
         "QUESTION VERBATIM: %s" % e["text"],
         "1 ROUTE (Part 3.43): %s%s -- %s" % (e["route"]["route"], (" " + e["route"]["adaptor"]) if e["route"].get("adaptor") else "", e["route"].get("reason", ""))]
    if e["nonascii"]:
        L.append("2 CHARACTERS OUTSIDE ASCII: " + ", ".join("%s %s" % (c, unicodedata.name(c, "?")) for c in e["nonascii"]))
    else:
        L.append("2 CHARACTERS OUTSIDE ASCII: none")
    L.append("3 NORMALIZATION (SPNP, canonical order; steps that changed the text):")
    for name, before, after in e["steps"] or [("(none)", "", "")]:
        L.append("  %-30s %s" % (name, ("%r -> %r" % (before, after)) if before or after else ""))
    L.append("4 TOKENS:")
    for w, l, s, f in e["rows"]:
        L.append("  %-16s %s" % (w, "stopword (Part 1.9)" if l is None else "letters %2d  vowel groups %d%s" % (l, s, ("  [" + f + "]") if f else "")))
    if e["n"] is None:
        L.append("5 COUNTS: none -- ZERO-COUNT, no coordinate (Part 3.43)")
    else:
        L.append("5 COUNTS: n = %s; residues %s; anchor P%d by %s" % (e["n"], e["residues"], e["anchor"], e["decided"]))
        L.append("6 MARGINS (one unit more or fewer in a single count):")
        for k, label in (("n1", "words"), ("n2", "letters"), ("n3", "vowel groups")):
            L.append("  %s %-13s %s" % (k, label, "; ".join(e["margins"][k]) or "anchor holds"))
    L.append("7 NOT COUNTED (Part 1.9; L-510): " + ("; ".join("%s: %s" % (k, ", ".join(v)) for k, v in e["blind"].items()) or "no negation, quantity or modal")
             + " | word order is never read; direction and roles are declared (L-510, L-511)")
    L.append(status(e))
    L.append("======= END M381 LINGUISTIC EXAMINATION =======")
    return "\n".join(L)


def selftest():
    checks = []
    c = lambda label, ok: checks.append((label, bool(ok)))
    c("the trace reproduces canonical SPNP", trace("What’s the 21st century's ½ of R&amp;D—x²?")[1] == cr.spnp("What’s the 21st century's ½ of R&amp;D—x²?"))
    a, b = examine("Why don’t we dream?"), examine("Why don't we dream?")
    c("a curly apostrophe is folded and reaches the anchor of the straight one", a["anchor"] == b["anchor"] and "FOLDED" in status(a) and "FOLDED" not in status(b))
    p, q = examine("Is life meaningful?"), examine("Is life not meaningful?")
    c("negation is reported and shares the coordinate", p["anchor"] == q["anchor"] and "negation" in q["blind"])
    c("every modal is reported as not counted", examine("Must I be free?")["blind"].get("modality") == ["must"])
    ru = examine("Что такое сознание?")
    c("a Cyrillic question is routed to its adaptor (P6), not P9", ru["route"]["route"] == "ADAPTED" and ru["anchor"] == 6 and "ROUTED" in status(ru))
    zc = examine("什么是意识？")
    c("a script with no adaptor is ZERO-COUNT", zc["anchor"] is None and "ZERO-COUNT" in status(zc))
    e = examine("What is the reality of science?")
    c("the anchor equals canonical_reference.navigate", e["anchor"] == cr.navigate("What is the reality of science?")["anchor"])
    c("vowel-group flags catch reality and science", {w for w, l, s, f in e["rows"] if f} >= {"reality", "science"})
    m = examine("What is love?")
    c("margins agree with determine_anchor", all(cr.determine_anchor(*[m["n"][j] + (d if j == i else 0) for j in range(3)])[0] != m["anchor"]
                                                   for i, k in enumerate(("n1", "n2", "n3")) for d in (-1, 1)
                                                   if ("%+d" % d) in " ".join(m["margins"][k])))
    c("negative control: a plain question reads CLEAR with nothing uncounted", status(m).startswith("LINGUISTIC EXAMINATION (M381): CLEAR |") and status(m).endswith("not counted: none"))
    for label, ok in checks:
        print("%-72s %s" % (label, "PASS" if ok else "FAIL"))
    ok = all(v for _, v in checks)
    print("M381 SELFTEST: %s (%d/%d)" % ("PASS" if ok else "FAIL", sum(v for _, v in checks), len(checks)))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    if len(a) == 2 and a[0] == "--status":
        print(status(examine(a[1])))
        sys.exit(0)
    if len(a) == 1 and not a[0].startswith("--"):
        print(report(examine(a[0])))
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
