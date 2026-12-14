#!/usr/bin/env python3
"""Check that an edit kept every number, citation, code span, hedge and protected term.

Usage:
    python3 -I check_conservation.py before.md after.md [--terms FILE] [--strict]

Use it wherever a text is edited instead of regenerated: the language fixes of Stage 6a, the
combined units and seam pass of Stage 6c, and the sharpening pass of Stage 8. It compares the
two texts as multisets of tokens and prints every token that appears a different number of
times. If both files carry skeleton unit markers (<!-- U3.2 -->), it compares unit by unit, and
a unit found in only one file is reported.

Token classes:
  numbers    123, 1,024, 3.5, 42%, 10^6 (thousands separators are dropped before comparing)
  citations  [3], [3, 7], [3-5], \\cite{key}, \\citep{a,b}, (Author, 2024), Author et al. (2024)
  code       `inline code`
  hedges     may, might, can, could, suggests, indicates, appears, likely, possibly, ...
  terms      each line of --terms FILE (for example the glossary's terms), matched whole-word,
             case-insensitive

A reported delta is a question, not an error: the edit may have been asked for. A clean result
says only that these tokens survived. It cannot see a reversed comparison, a moved citation, a
dropped "not", or a claim made stronger with the same words; those stay with the reader.

Exit status is 0, or 1 with --strict when any delta is found.
"""
import argparse
import re
import sys
from collections import Counter

UNIT = re.compile(r"<!--\s*(U[\w.\-]+)\s*-->")
NUMBER = re.compile(r"(?<![\w.])\d{1,3}(?:,\d{3})+(?:\.\d+)?%?|(?<![\w.])\d+(?:\.\d+)?(?:\^\d+)?%?")
BRACKET_CITE = re.compile(r"\[(\d+(?:\s*[,\u2013\-]\s*\d+)*)\]")
LATEX_CITE = re.compile(r"\\cite[a-z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")
AUTHOR_YEAR = re.compile(
    r"\b([A-Z][A-Za-z'\-]+(?: et al\.| and [A-Z][A-Za-z'\-]+)?),? \(?((?:19|20)\d\d[a-z]?)\)?")
CODE = re.compile(r"`([^`]+)`")
HEDGES = ("may", "might", "can", "could", "would", "suggests", "suggest", "indicates",
          "indicate", "appears", "appear", "seems", "likely", "unlikely", "possibly",
          "probably", "perhaps", "approximately", "about", "around", "roughly", "at most",
          "at least", "up to", "only", "some", "most", "often", "typically", "usually")


def fold(text):
    return (text.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")
            .replace("\u00a0", " "))


def tokens(text, terms):
    text = fold(text)
    found = Counter()
    for m in CODE.finditer(text):
        found["code: " + m.group(1)] += 1
    prose = CODE.sub(" ", text)
    for m in LATEX_CITE.finditer(prose):
        for key in m.group(1).split(","):
            found["cite: " + key.strip()] += 1
    for m in BRACKET_CITE.finditer(prose):
        for part in re.split(r"\s*,\s*", m.group(1)):
            found["cite: [" + part.replace(" ", "") + "]"] += 1
    for m in AUTHOR_YEAR.finditer(prose):
        found["cite: " + m.group(1) + " " + m.group(2)] += 1
    bare = LATEX_CITE.sub(" ", BRACKET_CITE.sub(" ", prose))
    bare = UNIT.sub(" ", bare)
    for m in NUMBER.finditer(bare):
        found["number: " + m.group(0).replace(",", "")] += 1
    low = bare.lower()
    for h in HEDGES:
        n = len(re.findall(r"\b" + re.escape(h) + r"\b", low))
        if n:
            found["hedge: " + h] += n
    for t in terms:
        n = len(re.findall(r"(?<!\w)" + re.escape(t.lower()) + r"(?!\w)", low))
        if n:
            found["term: " + t] += n
    return found


def split_units(text):
    parts = UNIT.split(text)
    if len(parts) == 1:
        return None
    units = {}
    for i in range(1, len(parts), 2):
        units[parts[i]] = units.get(parts[i], "") + parts[i + 1]
    return units


def compare(label, before, after, terms):
    a, b = tokens(before, terms), tokens(after, terms)
    lines = []
    for key in sorted(set(a) | set(b)):
        if a[key] != b[key]:
            lines.append(f"  {key}: {a[key]} -> {b[key]}")
    if lines:
        print(f"{label}: {len(lines)} delta(s)")
        print("\n".join(lines))
    return len(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--terms", help="file with one protected term per line")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any delta")
    args = ap.parse_args()
    before = open(args.before, encoding="utf-8").read()
    after = open(args.after, encoding="utf-8").read()
    terms = []
    if args.terms:
        terms = [t.strip() for t in open(args.terms, encoding="utf-8")
                 if t.strip() and not t.startswith("#")]
    ub, ua = split_units(before), split_units(after)
    deltas = 0
    if ub is not None and ua is not None:
        for u in sorted(set(ub) - set(ua)):
            print(f"{u}: only in {args.before}")
            deltas += 1
        for u in sorted(set(ua) - set(ub)):
            print(f"{u}: only in {args.after}")
            deltas += 1
        for u in sorted(set(ub) & set(ua)):
            deltas += compare(u, ub[u], ua[u], terms)
    else:
        deltas += compare("whole text", before, after, terms)
    print(f"\n{deltas} delta(s). Each is a question for the reader, not an error.")
    sys.exit(1 if args.strict and deltas else 0)


if __name__ == "__main__":
    main()
