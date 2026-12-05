#!/usr/bin/env python3
"""linguistic_examination.py -- Linguistic Examination of a question (PROPOSED; not canonical).

Shows, for one question, exactly how its words become the three counts and the anchor, and how
safely: route by script, typography, every normalization step that changed the text, the token
table, the votes, the margins of each count, and words whose syllable count is rule-defined in a
way a dictionary may not share. It changes no canonical value: the canonical anchor is always the
one canonical_reference.py gives for the verbatim text.

    python3 proposals/linguistic-examination/linguistic_examination.py "What's the meaning of life?"
    python3 proposals/linguistic-examination/linguistic_examination.py --study FILE   # one line per question
    python3 proposals/linguistic-examination/linguistic_examination.py --selftest
    python3 proposals/linguistic-examination/linguistic_examination.py --syllables       # rule and flag vs held-out list

The proposed typographic fold (Part 1.12 item (10), PROPOSED) is shown beside the canonical value,
never in its place, until the Originator ratifies it. Standard library only.
"""
import os, re, sys, unicodedata
from collections import Counter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(REPO, 'scripts'), os.path.join(REPO, 'tools')]
import canonical_reference as cr  # noqa: E402
try:
    import adaptors  # noqa: E402
except Exception:  # the examination still runs where the adaptor registry is absent
    adaptors = None

# ---------- proposed Part 1.12 item (10): typographic fold ----------
APOSTROPHES = "’‘ʼʻ′´`＇"
QUOTES = "“”„‟«»″＂"
HYPHENS = "‐‑‒−﹣－"
_APOS = dict.fromkeys(map(ord, APOSTROPHES), "'")
_QUOT = dict.fromkeys(map(ord, QUOTES), '"')
_DASH = dict.fromkeys(map(ord, HYPHENS), "-")
LATIN_SPECIAL = {"æ": "ae", "Æ": "AE", "œ": "oe", "Œ": "OE", "ß": "ss", "ẞ": "SS", "ø": "o", "Ø": "O",
                 "ł": "l", "Ł": "L", "đ": "d", "Đ": "D", "ð": "d", "Ð": "D", "þ": "th", "Þ": "TH", "ı": "i"}


def fold(text):
    """Typographic apostrophes, quotes and hyphens to ASCII; compatibility forms (ligatures, full-width)
    by NFKC; diacritics removed from Latin letters only; a frozen table for Latin letters with no
    decomposition. Non-Latin text is left as it is (it is routed by Part 3.43)."""
    t = unicodedata.normalize("NFKC", text).translate(_APOS).translate(_QUOT).translate(_DASH)
    t = "".join(LATIN_SPECIAL.get(c, c) for c in t)
    out = []
    for c in unicodedata.normalize("NFD", t):
        if unicodedata.combining(c) and out and "LATIN" in unicodedata.name(out[-1], ""):
            continue
        out.append(c)
    return unicodedata.normalize("NFC", "".join(out))


# ---------- normalization trace (same steps, same order as cr.spnp) ----------
SPNP_STEPS = [
    ("1.12(6) character references", cr.decode_character_references),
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


def trace(text):
    steps, t = [], text
    for name, fn in SPNP_STEPS:
        new = fn(t)
        if new != t:
            steps.append((name, t, new))
        t = new
    assert t == cr.spnp(text), "trace diverged from canonical SPNP"
    return steps, t


# ---------- syllable-rule uncertainty (Part 1.11 is a rule; M332: 77.2% dictionary agreement) ----------
HIATUS = re.compile(r"(ia|io(?!n)|eo|ua|ue(?!$)|ui|ie(?![sdf]?$)|iet|iot|oe(?!$)|ea$|eal(?!$|s$)|eing|ying|oing|aos|uo)")
FINAL_Y = re.compile(r"[^aeiouy]y$")
INTERNAL_E = re.compile(r"e(?:thing|where|one|body|ment)$|[^aeiou]le$")


def syllable_flag(word):
    w = word.lower()
    if HIATUS.search(w):
        return "adjacent vowels the rule counts once; a dictionary may count two"
    if FINAL_Y.search(w) and len(w) > 3:
        return "final -y after a consonant, which the rule does not count; a dictionary may count one more"
    if INTERNAL_E.search(w):
        return "silent or syllabic e/le; a dictionary may differ by one"
    return ""



# ---------- what the coordinate cannot see (L-510: the counts read no word order) ----------
BLIND = {
    "negation": {"not", "no", "nor"},
    "quantity": {"all", "some", "any", "each", "every", "no"},
    "modality": {"can", "will", "would", "should", "could"},
}
COUNTED_MODALS = {"may", "might", "must", "shall", "do", "does", "did", "has", "have", "had"}


def blind_features(normalized_tokens):
    """Meaning-bearing words the stopword list (Part 1.9) removes, so a question that differs only in them
    lands at the same coordinate; plus the modals the list keeps, which makes modality inconsistent."""
    low = [t.lower() for t in normalized_tokens]
    found = {k: sorted({w for w in low if w in v}) for k, v in BLIND.items()}
    found = {k: v for k, v in found.items() if v}
    kept_modals = sorted({w for w in low if w in {"may", "might", "must", "shall"}})
    return found, kept_modals

# ---------- margins ----------
def margins(n1, n2, n3):
    a = cr.determine_anchor(n1, n2, n3)[0]
    out = {}
    for i, name in enumerate(("n1", "n2", "n3")):
        moves = []
        for d in (-1, 1):
            m = [n1, n2, n3]
            m[i] += d
            if m[i] >= 0:
                b = cr.determine_anchor(*m)[0]
                if b != a:
                    moves.append("%+d -> P%d" % (d, b))
        out[name] = moves
    return out


def route_of(text):
    if adaptors is None:
        return {"route": "UNKNOWN", "reason": "adaptor registry not available"}
    try:
        return adaptors.route(text)
    except Exception as e:  # pragma: no cover
        return {"route": "UNKNOWN", "reason": "%s: %s" % (type(e).__name__, e)}


def examine(text):
    r = cr.navigate(text)
    steps, normalized = trace(text)
    tokens = cr.extract_words(normalized)
    folded = fold(text)
    rf = cr.navigate(folded) if folded != text else r
    nonascii = sorted({c for c in text if ord(c) > 127})
    rows = []
    for tok in tokens:
        stop = tok.lower() in cr.CANONICAL_STOPWORDS
        rows.append(dict(token=tok, stop=stop,
                         letters=None if stop else len(cr.letters_only(tok)),
                         syllables=None if stop else cr.count_syllables(tok),
                         flag="" if stop else syllable_flag(cr.letters_only(tok))))
    anchor, r1, r2, r3, tfi = cr.determine_anchor(r["n1"], r["n2"], r["n3"])
    votes = Counter([r1, r2, r3]).most_common(1)[0][1]
    # Meaning-bearing words are read from the folded text, so the report does not depend on typing.
    blind, kept_modals = blind_features(cr.extract_words(cr.spnp(fold(text))))
    return dict(blind=blind, kept_modals=kept_modals, text=text, route=route_of(text), result=r, steps=steps, normalized=normalized, rows=rows,
                residues=(r1, r2, r3), decided=("unanimous" if votes == 3 else "majority" if votes == 2 else "tie to r1"),
                margins=margins(r["n1"], r["n2"], r["n3"]), nonascii=nonascii, folded=folded, folded_result=rf)


def report(e):
    r, L = e["result"], []
    L.append("======= LINGUISTIC EXAMINATION (PROPOSED instrument; canonical values unchanged) =======")
    L.append("QUESTION VERBATIM: %s" % e["text"])
    ro = e["route"]
    L.append("1 ROUTE (Part 3.43): %s%s -- %s" % (ro.get("route"), (" " + ro["adaptor"]) if ro.get("adaptor") else "", ro.get("reason", "")))
    if ro.get("route") not in ("CANONICAL", "UNKNOWN"):
        L.append("  NOTE: the canonical extraction below does not apply to this question; its coordinate is the adaptor's or none (ZERO-COUNT).")
    if e["nonascii"]:
        L.append("2 TYPOGRAPHY: characters outside ASCII: " + ", ".join("%s %s" % (c, unicodedata.name(c, "?")) for c in e["nonascii"]))
        rf = e["folded_result"]
        if e["folded"] != e["text"]:
            same = (rf["n1"], rf["n2"], rf["n3"]) == (r["n1"], r["n2"], r["n3"])
            L.append("  canonical (verbatim): n = (%d, %d, %d), P%d" % (r["n1"], r["n2"], r["n3"], r["anchor"]))
            L.append("  with the proposed typographic fold: %r -> n = (%d, %d, %d), P%d  %s" % (
                e["folded"], rf["n1"], rf["n2"], rf["n3"], rf["anchor"],
                "SAME" if same else ("TYPOGRAPHY-SENSITIVE: the anchor depends on how the characters were typed" if rf["anchor"] != r["anchor"] else "counts differ, anchor same")))
        else:
            L.append("  the proposed fold changes nothing")
    else:
        L.append("2 TYPOGRAPHY: plain ASCII; no typographic sensitivity")
    L.append("3 NORMALIZATION TRACE (SPNP, in canonical order; only steps that changed the text):")
    for name, before, after in e["steps"] or [("(none)", "", "")]:
        L.append("  %-30s %s" % (name, ("%r -> %r" % (before, after)) if before or after else ""))
    L.append("4 TOKENS:")
    for row in e["rows"]:
        if row["stop"]:
            L.append("  %-16s stopword (Part 1.9)" % row["token"])
        else:
            L.append("  %-16s content  letters %2d  syllables %d%s" % (row["token"], row["letters"], row["syllables"],
                                                                       ("  [" + row["flag"] + "]") if row["flag"] else ""))
    L.append("5 COUNTS: n1 = %d words, n2 = %d letters, n3 = %d syllables; residues r = %s; anchor P%d (%s) by %s" % (
        r["n1"], r["n2"], r["n3"], e["residues"], r["anchor"], r["anchor_name"], e["decided"]))
    m = e["margins"]
    fragile = [k for k in ("n1", "n2", "n3") if m[k]]
    L.append("6 MARGINS (does a change of one unit in a single count move the anchor?):")
    for k, label in (("n1", "one word more/less"), ("n2", "one letter more/less (e.g. a spelling variant)"), ("n3", "one syllable more/less")):
        L.append("  %s %-46s %s" % (k, label, "; ".join(m[k]) if m[k] else "anchor holds"))
    flagged = [row["token"] for row in e["rows"] if row["flag"]]
    L.append("7 SYLLABLE RULE (Part 1.11 defines n3; M332 dictionary agreement 0.772): %s" % (
        ("flagged " + ", ".join(flagged) + "; " + ("a one-syllable difference MOVES the anchor" if m["n3"] else "a one-syllable difference leaves the anchor")) if flagged else "no flagged words"))
    L.append("8 WHAT THE COORDINATE CANNOT SEE (Part 1.9 removes these; L-510: word order is never read):")
    if e["blind"]:
        for k, ws in e["blind"].items():
            L.append("  %-9s %s -- a question differing only here lands at the same coordinate" % (k, ", ".join(ws)))
    else:
        L.append("  no negation, quantity or removed modal in this question")
    if e["kept_modals"]:
        L.append("  modality  %s is COUNTED, while can/should/would/will/could are removed: modality is read inconsistently" % ", ".join(e["kept_modals"]))
    L.append("  word order: any reordering of the same words gives the same counts; direction and roles are declared, not computed (L-510, L-511)")
    status = []
    if e["nonascii"] and e["folded_result"]["anchor"] != r["anchor"]:
        status.append("TYPOGRAPHY-SENSITIVE")
    if flagged and m["n3"]:
        status.append("SYLLABLE-RULE-SENSITIVE")
    if ro.get("route") not in ("CANONICAL", "UNKNOWN"):
        status.append("ROUTED (" + str(ro.get("route")) + ")")
    L.append("9 STATUS: %s; margins fragile in %s" % (", ".join(status) or "LINGUISTICALLY CLEAR", ", ".join(fragile) or "none"))
    L.append("======= END LINGUISTIC EXAMINATION =======")
    return "\n".join(L)


def selftest():
    ok = True

    def check(label, cond):
        nonlocal ok
        ok &= bool(cond)
        print(("PASS " if cond else "FAIL ") + label)
    check("trace reproduces canonical SPNP", trace("What's the 21st century's ½ of R&amp;D—x²?")[1] == cr.spnp("What's the 21st century's ½ of R&amp;D—x²?"))
    check("fold: curly apostrophe", fold("don’t") == "don't")
    check("fold: diacritics on Latin letters", fold("naïve café Gödel résumé") == "naive cafe Godel resume")
    check("fold: special Latin letters", fold("encyclopædia Straße Øresund") == "encyclopaedia Strasse Oresund")
    check("fold: non-Latin left unchanged", fold("Что такое сознание?") == "Что такое сознание?" and fold("λόγος") == "λόγος")
    check("fold: ASCII unchanged", all(fold(q) == q for q in ["What is love?", "Why don't we dream?", "x^2 + y_1 = 3"]))
    e = examine("What’s the meaning of life?")
    check("examination flags curly-apostrophe sensitivity", "TYPOGRAPHY-SENSITIVE" in report(e))
    check("canonical anchor is the verbatim one", e["result"]["anchor"] == cr.navigate("What’s the meaning of life?")["anchor"])
    check("margins: anchor_of agrees with navigate", cr.determine_anchor(e["result"]["n1"], e["result"]["n2"], e["result"]["n3"])[0] == e["result"]["anchor"])
    a, b = examine("Is life meaningful?"), examine("Is life not meaningful?")
    check("negation is invisible to the coordinate and reported", a["result"]["anchor"] == b["result"]["anchor"] and "negation" in b["blind"])
    check("negation read through a curly apostrophe", "negation" in examine("Isn\u2019t life meaningful?")["blind"])
    check("quantity reported", "quantity" in examine("Do all people suffer?")["blind"])
    check("kept modal reported", examine("Must I be free?")["kept_modals"] == ["must"])
    print("SELFTEST", "PASS" if ok else "FAIL")
    return ok


def study(path):
    qs = [l.strip() for l in open(path, encoding="utf-8") if l.strip() and not l.startswith("#")]
    for q in qs:
        e = examine(q)
        r = e["result"]
        print("P%-2d n=(%d,%d,%d) fragile=%s typography=%s | %s" % (
            r["anchor"], r["n1"], r["n2"], r["n3"], ",".join(k for k in ("n1", "n2", "n3") if e["margins"][k]) or "-",
            "SENSITIVE" if e["nonascii"] and e["folded_result"]["anchor"] != r["anchor"] else "-", q))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(0 if selftest() else 1)
    if len(sys.argv) == 2 and sys.argv[1] == "--syllables":
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "syllable_heldout.txt")
        ref = {l.split()[0]: int(l.split()[1]) for l in open(path, encoding="utf-8") if l.strip() and not l.startswith("#")}
        wrong = {w for w, n in ref.items() if cr.count_syllables(w) != n}
        flagged = {w for w in ref if syllable_flag(w)}
        print("rule correct %d/%d; errors flagged %d/%d; correct words flagged %d/%d" % (
            len(ref) - len(wrong), len(ref), len(wrong & flagged), len(wrong), len(flagged - wrong), len(ref) - len(wrong)))
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--study":
        study(sys.argv[2])
        sys.exit(0)
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    print(report(examine(sys.argv[1])))
