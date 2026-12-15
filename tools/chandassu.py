#!/usr/bin/env python3
"""Telugu chandassu (prosody) checker — standard library only.

Syllabifies Telugu text into aksharas, classifies each as laghu (L, light)
or guru (G, heavy), groups them into ganas, and checks verses against
known vrutta (syllabic) and jaati metres.

Usage:
    python3 tools/chandassu.py scan "మనోబుద్ధ్యహంకారచిత్తాని నాహం"
    python3 tools/chandassu.py check --metre utpalamala "line1" "line2" ...
    python3 tools/chandassu.py check --metre ataveladi < verse.txt
    python3 tools/chandassu.py metres

Laghu/guru rules implemented (standard Telugu chandassu):
  * A syllable with a long vowel (aa, ii, uu, ee, ai, oo, au, vocalic rii)
    is guru.
  * A syllable carrying anusvara (ం) or visarga (ః) is guru.
    Ardhanusvara (ఁ, candrabindu) does NOT by itself make a syllable guru.
  * A short syllable immediately before a conjunct consonant
    (samyuktaaksharam) is guru.
  * A syllable closed by a final halant consonant (e.g. డున్) is guru.
  * Everything else is laghu.

Known limits (see README): yati and prasa are reported for the four great
vruttas only as information, not enforced as pass/fail; rare licences
(e.g. laghu before certain conjuncts in some traditions) are not modelled.
"""
import argparse
import re
import sys

VIRAMA = "\u0c4d"          # ్
LONG_SIGNS = set("ాీూేైోౌౄ")       # ా ీ ూ ే ై ో ౌ ౄ
LONG_VOWELS = set("ఆఈఊఏఐఓఔౠ")   # ఆ ఈ ఊ ఏ ఐ ఓ ఔ ౠ
GURU_MARKS = set("ంః")               # anusvara, visarga (not ఁ)
CONS = r"[\u0c15-\u0c39\u0c58-\u0c5a]"
AKSHARA_RE = re.compile(
    r"[\u0c05-\u0c14\u0c60-\u0c61][\u0c3e-\u0c4c\u0c62-\u0c63]?[\u0c00-\u0c03]?"
    r"|(?:" + CONS + VIRAMA + r")*" + CONS +
    r"[\u0c3e-\u0c4c\u0c62-\u0c63]?[\u0c00-\u0c03]?(?!" + VIRAMA + r")"
    r"|" + CONS + VIRAMA  # bare halant, merged into previous akshara
)
PUNCT_RE = re.compile(r"[\s।॥.,;:!?\"'“”‘’()\[\]{}|/\\\-–—0-9౦-౯]+")


def split_aksharas(text):
    """Split Telugu text into aksharas (orthographic syllables).

    Conjuncts stay with the syllable they onset; a trailing bare
    consonant+virama (coda, e.g. final న్) merges into the previous
    akshara. Raises ValueError on characters that cannot be segmented.
    """
    cleaned = PUNCT_RE.sub("", text)
    parts = AKSHARA_RE.findall(cleaned)
    merged = []
    for p in parts:
        if re.fullmatch(CONS + VIRAMA, p) and merged:
            merged[-1] += p
        else:
            merged.append(p)
    if "".join(merged) != cleaned:
        raise ValueError(
            "could not segment %r (got %s); is it Telugu script?" % (text, merged))
    return merged


def is_guru(ak, next_ak):
    if any(c in LONG_SIGNS or c in LONG_VOWELS for c in ak):
        return True
    if any(c in GURU_MARKS for c in ak):
        return True
    if ak.endswith(VIRAMA):        # closed syllable, e.g. డున్
        return True
    # Guru if the NEXT akshara begins with a conjunct (a virama that is
    # not merely its final coda).
    if next_ak and VIRAMA in next_ak[:-1]:
        return True
    return False


def weights_of(text):
    """Return (aksharas, weight string over 'L'/'G')."""
    aks = split_aksharas(text)
    w = "".join(
        "G" if is_guru(a, aks[i + 1] if i + 1 < len(aks) else None) else "L"
        for i, a in enumerate(aks))
    return aks, w


# --- ganas -----------------------------------------------------------------
GANAS = {           # trisyllabic ganas, plus la/ga
    "GGG": "ma", "LGG": "ya", "GLG": "ra", "LLG": "sa",
    "GGL": "ta", "LGL": "ja", "GLL": "bha", "LLL": "na",
    "L": "la", "G": "ga", "LG": "va",
}
GANA_TELUGU = {"ma": "మ", "ya": "య", "ra": "ర", "sa": "స", "ta": "త",
               "ja": "జ", "bha": "భ", "na": "న", "la": "ల", "ga": "గ",
               "va": "వ"}

# Indra / surya ganas used by jaati metres (variable length).
INDRA_GANAS = {"LLLG": "naga", "LLGL": "sala", "LLLL": "nala",
               "GLL": "bha", "GLG": "ra", "GGL": "ta"}
SURYA_GANAS = {"LLL": "na", "GL": "ha"}   # హ గణం = GL (also called gala)


def group_ganas(weights):
    """Group a weight string into trisyllabic ganas from the left.

    A trailing 1- or 2-syllable remainder is named la/ga/va where possible.
    """
    out, i = [], 0
    while i < len(weights):
        chunk = weights[i:i + 3]
        if len(chunk) == 3:
            out.append(GANAS[chunk]); i += 3
        else:
            out.append(GANAS.get(chunk, "?")); i += len(chunk)
    return out


# --- metres ----------------------------------------------------------------
# name -> (telugu name, gana sequence, yati position or None)
VRUTTAS = {
    "utpalamala":       ("ఉత్పలమాల", ["bha", "ra", "na", "bha", "bha", "ra", "va"], 10),
    "champakamala":     ("చంపకమాల", ["na", "ja", "bha", "ja", "ja", "ja", "ra"], 11),
    "shardoolam":       ("శార్దూలం", ["ma", "sa", "ja", "sa", "ta", "ta", "ga"], 13),
    "mattebham":        ("మత్తేభం", ["sa", "bha", "ra", "na", "ma", "ya", "va"], 14),
    "sragdhara":        ("స్రగ్ధర", ["ma", "ra", "bha", "na", "ya", "ya", "ya"], 8),
    "bhujanga-prayatam": ("భుజంగ ప్రయాతం", ["ya", "ya", "ya", "ya"], None),
    "totakam":          ("తోటకం", ["sa", "sa", "sa", "sa"], None),
    "indravajra":       ("ఇంద్రవజ్రం", ["ta", "ta", "ja", "ga", "ga"], None),
    "upendravajra":     ("ఉపేంద్రవజ్రం", ["ja", "ta", "ja", "ga", "ga"], None),
}
_GANA_PATTERN = {v: k for k, v in GANAS.items()}


def vrutta_pattern(name):
    return "".join(_GANA_PATTERN[g] for g in VRUTTAS[name][1])


# Jaati metres: per-line list of gana classes ('surya' / 'indra').
# Ataveladi alternates; the ettugeeti of Seesam is not checked (see README).
JAATIS = {
    "ataveladi": ("ఆటవెలది",
                  [["surya"] * 3 + ["indra"] * 2,
                   ["surya"] * 5,
                   ["surya"] * 3 + ["indra"] * 2,
                   ["surya"] * 5]),
    "tetageeti": ("తేటగీతి", [["surya"] + ["indra"] * 2 + ["surya"] * 2] * 4),
    "seesam":    ("సీసం", [["indra"] * 6 + ["surya"] * 2] * 4),
}


def segment_jaati(weights, classes):
    """Segment weights into the given sequence of surya/indra ganas.

    Returns list of gana names, or None if impossible. Dynamic programming,
    because indra ganas are 3-4 syllables and surya ganas 2-3.
    """
    tables = {"surya": SURYA_GANAS, "indra": INDRA_GANAS}
    memo = {}

    def go(pos, idx):
        if idx == len(classes):
            return [] if pos == len(weights) else None
        key = (pos, idx)
        if key in memo:
            return memo[key]
        result = None
        for pat, name in tables[classes[idx]].items():
            if weights.startswith(pat, pos):
                rest = go(pos + len(pat), idx + 1)
                if rest is not None:
                    result = [name] + rest
                    break
        memo[key] = result
        return result

    return go(0, 0)


# --- checking ---------------------------------------------------------------
def check_line(metre, line, line_index=0):
    """Check one line. Returns dict with ok, aks, weights, detail."""
    aks, w = weights_of(line)
    if metre in VRUTTAS:
        expected = vrutta_pattern(metre)
        if w == expected:
            return dict(ok=True, aks=aks, weights=w, expected=expected,
                        detail="matches %s (%s)" % (metre, "-".join(VRUTTAS[metre][1])))
        # first mismatch
        pos = next((i for i in range(min(len(w), len(expected)))
                    if w[i] != expected[i]), min(len(w), len(expected)))
        if len(w) != len(expected):
            detail = ("expected %d aksharas, got %d; first mismatch at "
                      "akshara %d" % (len(expected), len(w), pos + 1))
        else:
            detail = ("first mismatch at akshara %d (%s): expected %s, got %s"
                      % (pos + 1, aks[pos], expected[pos], w[pos]))
        return dict(ok=False, aks=aks, weights=w, expected=expected,
                    detail=detail, mismatch=pos)
    if metre in JAATIS:
        specs = JAATIS[metre][1]
        classes = specs[line_index % len(specs)]
        ganas = segment_jaati(w, classes)
        if ganas:
            return dict(ok=True, aks=aks, weights=w, expected=None,
                        detail="ganas: " + " ".join(ganas))
        return dict(ok=False, aks=aks, weights=w, expected=None,
                    detail="cannot segment into %s ganas" % "+".join(classes))
    raise ValueError("unknown metre %r (try: %s)"
                     % (metre, ", ".join(sorted(list(VRUTTAS) + list(JAATIS)))))


def check_verse(metre, lines):
    return [check_line(metre, ln, i) for i, ln in enumerate(lines)]


# --- CLI --------------------------------------------------------------------
def _print_scan(line):
    aks, w = weights_of(line)
    print(line)
    print("  aksharas (%d): %s" % (len(aks), " ".join(aks)))
    print("  weights:       %s" % " ".join(w))
    print("  ganas:         %s" % " ".join(
        "%s(%s)" % (g, GANA_TELUGU.get(g, "?")) for g in group_ganas(w)))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Telugu chandassu checker")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_scan = sub.add_parser("scan", help="syllabify and weigh lines")
    p_scan.add_argument("lines", nargs="+")
    p_check = sub.add_parser("check", help="check lines against a metre")
    p_check.add_argument("--metre", required=True)
    p_check.add_argument("lines", nargs="*",
                         help="verse lines; reads stdin if omitted")
    sub.add_parser("metres", help="list supported metres")
    args = ap.parse_args(argv)

    if args.cmd == "metres":
        for name, (te, ganas, yati) in VRUTTAS.items():
            print("%-18s %s  %s  (%d aksharas%s)" % (
                name, te, "-".join(ganas), len(vrutta_pattern(name)),
                ", yati %d" % yati if yati else ""))
        for name, (te, specs) in JAATIS.items():
            print("%-18s %s  jaati: %s" % (
                name, te, " / ".join("+".join(s) for s in specs)))
        return 0

    if args.cmd == "scan":
        for line in args.lines:
            _print_scan(line)
        return 0

    lines = args.lines or [ln.strip() for ln in sys.stdin if ln.strip()]
    if not lines:
        print("no lines given", file=sys.stderr)
        return 2
    metre = args.metre.lower()
    try:
        results = check_verse(metre, lines)
    except ValueError as e:
        print("error:", e, file=sys.stderr)
        return 2
    all_ok = True
    for i, (line, r) in enumerate(zip(lines, results), 1):
        all_ok = all_ok and r["ok"]
        print("line %d: %s" % (i, "PASS" if r["ok"] else "FAIL"))
        print("  %s" % line)
        print("  %s" % " ".join(r["aks"]))
        print("  %s" % " ".join(r["weights"]))
        if r["expected"]:
            print("  %s  (expected)" % " ".join(r["expected"]))
        print("  %s" % r["detail"])
    print("OVERALL: %s (%s)" % ("PASS" if all_ok else "FAIL", metre))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
