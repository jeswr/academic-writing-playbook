#!/usr/bin/env python3
"""Sentence, paragraph and section measures for a Markdown paper draft.

Usage:
    python3 -I check_lengths.py paper.md [--exempt REGEX] [--targets]

Expects Markdown: '#' headings, '|' tables, '>' figure placeholders and captions,
bold run-in heads, numbered steps and [n] citations. A plain-text file with no
headings is measured as one section, which is how to measure a sample article
converted to text (one paragraph per line, or paragraphs separated by blank lines).

Prints, per section: words, median sentence length, shares of sentences under 10
and over 30 words, the count over 40, the share of sentences that open with a
connective, and paragraph measures. Then one line for all body sections (sections
matching --exempt are left out, e.g. story sections), then per-1,000-word rates of
hedges, contrast markers, intensifiers and "we", then abstract and key-points word
counts. With --targets it flags misses against the default targets below.
"""
import argparse
import re
import statistics as st
import sys

ABBR = r"(?:e\.g|i\.e|et al|etc|vs|cf|Fig|Sec|No|approx|St|Inc|U\.S|U\.K)"
CONNECTIVES = (
    "However|Moreover|Furthermore|In addition|Additionally|For example|For instance|First|Second|"
    "Third|Finally|Thus|Therefore|Hence|Consequently|As a result|In contrast|By contrast|Instead|"
    "Similarly|Likewise|Specifically|In particular|Indeed|Nevertheless|Nonetheless|Yet|Still|Then|"
    "Also|Overall|In summary|In short|Conversely|On the other hand|Because|Although|While|Whereas|Since"
)
CONN = re.compile(r"^(" + CONNECTIVES + r")\b")
HEDGES = re.compile(
    r"\b(may|might|could|likely|unlikely|suggests?|appears?|seems?|perhaps|possibly|potentially|often|"
    r"typically|generally|tends?|arguably|presumably|roughly|approximately|largely|usually|"
    r"in principle|we believe|we expect|to some extent)\b", re.I)
CONTRAST = re.compile(
    r"\b(however|but|yet|although|though|while|whereas|nevertheless|nonetheless|in contrast|"
    r"by contrast|instead|despite|still)\b", re.I)
INTENSIFIERS = re.compile(
    r"\b(very|highly|extremely|significantly|substantially|crucial|critical|essential|novel|powerful|"
    r"dramatic|unprecedented|fundamentally|remarkable|tremendous|enormous|vital|pivotal|key|major|"
    r"huge|vast|truly|clearly|obviously|indeed|notably|importantly|strongly|deeply|seamless|robust|"
    r"comprehensive)\b", re.I)
WE = re.compile(r"\b(we|our|us)\b", re.I)
FRONT = {"abstract": "abstract", "key insights": "key points", "key points": "key points"}

# Default targets (from ten recent articles in a magazine-style computing venue; replace with
# your venue's measurements).
TARGETS = {
    "median_min": 17, "median_max": 22, "under10_max": 12, "over30_max": 10, "over40_max": 0,
    "conn_min": 10, "conn_max": 20, "short_para_max": 20,
}


def sentences(text):
    t = re.sub(r"\s*\[check:[^\]]*\]", "", text)
    t = re.sub(r"\s*\[AUTHOR:[^\]]*\]", "", t)
    t = re.sub(r"\s*\[(?:S?\d+)(?:\s*[,\u2013-]\s*S?\d+)*\]", "", t)
    t = re.sub(r"\*+", "", t)
    t = re.sub(r"\b(" + ABBR + r")\.", lambda m: m.group(1).replace(".", "\u2024") + "\u2024", t)
    t = re.sub(r"(\d)\.(\d)", "\\1\u2024\\2", t)
    parts = re.split(r"(?<=[.!?])[\"\u201d')\]]*\s+(?=[\"\u201c'(\[]?[A-Z0-9])", t)
    return [s for s in parts if s.strip()]


def words(s):
    return [w for w in s.split() if re.search(r"[A-Za-z0-9]", w)]


def measure(paras):
    S = [len(words(s)) for _, p in paras for s in p]
    P = [(sum(len(words(s)) for s in p), len(p)) for kind, p in paras if kind == "plain"]
    P = [(w, n) for w, n in P if w >= 15]
    if not S:
        return None
    pct = lambda n: round(100.0 * n / len(S))
    conn = sum(bool(CONN.match(s)) for _, p in paras for s in p)
    m = {
        "words": sum(S), "median": st.median(S), "under10": pct(sum(x < 10 for x in S)),
        "over30": pct(sum(x > 30 for x in S)), "over40": sum(x > 40 for x in S), "conn": pct(conn),
    }
    if P:
        m["para_median"] = st.median(w for w, _ in P)
        m["short_para"] = round(100.0 * sum(n <= 2 for _, n in P) / len(P))
    return m


def misses(m):
    out = []
    if not TARGETS["median_min"] <= m["median"] <= TARGETS["median_max"]:
        out.append("median")
    if m["under10"] > TARGETS["under10_max"]:
        out.append("<10")
    if m["over30"] > TARGETS["over30_max"]:
        out.append(">30")
    if m["over40"] > TARGETS["over40_max"]:
        out.append(">40")
    if not TARGETS["conn_min"] <= m["conn"] <= TARGETS["conn_max"]:
        out.append("connectives")
    if m.get("short_para", 0) > TARGETS["short_para_max"]:
        out.append("1-2 sentence paragraphs")
    return out


def report(name, paras, targets):
    m = measure(paras)
    if not m:
        return
    row = "%-30s %5d words | sentence median %4.1f | <10: %2d%% | >30: %2d%% | >40: %d | connective starts %2d%%" % (
        name[:30], m["words"], m["median"], m["under10"], m["over30"], m["over40"], m["conn"])
    if "para_median" in m:
        row += " | paragraph median %5.1f words, %d%% with 1-2 sentences" % (m["para_median"], m["short_para"])
    if targets:
        miss = misses(m)
        row += "  <- check: " + ", ".join(miss) if miss else "  ok"
    print(row)


def rates(paras):
    text = " ".join(s for _, p in paras for s in p)
    n = len(words(text)) or 1
    per_k = lambda rx: 1000.0 * len(rx.findall(text)) / n
    print("rates per 1,000 words: hedges %.1f | contrast markers %.1f | intensifiers %.1f | we/our/us %.1f"
          % (per_k(HEDGES), per_k(CONTRAST), per_k(INTENSIFIERS), per_k(WE)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--exempt", default=r"^$", help="regex of section headings to leave out of the ALL line")
    ap.add_argument("--targets", action="store_true", help="flag misses against the default targets")
    args = ap.parse_args()
    exempt = re.compile(args.exempt, re.I)

    sec, order, by_sec = "", [], {}
    front = {"abstract": [], "key points": []}
    has_headings = False
    buf = []

    def flush_plain():
        if buf:
            add("plain", " ".join(buf))
            buf.clear()

    def add(kind, line):
        if sec not in by_sec:
            by_sec[sec] = []
            order.append(sec)
        by_sec[sec].append((kind, sentences(line)))

    lines = open(args.path, encoding="utf-8").read().splitlines()
    has_headings = any(l.startswith("#") for l in lines)
    if not has_headings:
        sec = "(whole text)"
    for raw in lines:
        line = raw.strip()
        if not line:
            flush_plain()
            continue
        if line.startswith(("<!--", "|", ">", "**Table", "**Figure", "# ")):
            flush_plain()
            continue
        if line.startswith("#"):
            flush_plain()
            sec = line.lstrip("# ").strip()
            continue
        low = sec.lower()
        if low.startswith("references") or low.startswith("online supplement"):
            break
        if sec == "":
            continue
        if low in FRONT:
            front[FRONT[low]].append(line.lstrip("- "))
            continue
        if re.match(r"^\d+\.\s+", line):
            flush_plain()
            add("step", re.sub(r"^\d+\.\s+", "", line))
            continue
        if line.startswith(("- ", "* ")):
            flush_plain()
            add("step", line[2:])
            continue
        if line.startswith("**"):
            flush_plain()
            add("run-in", re.sub(r"^\*\*[^*]+\*\*\s*", "", line))
            continue
        if has_headings:
            # In Markdown a paragraph is a run of lines; most drafts use one line per paragraph.
            buf.append(line)
        else:
            add("plain", line)
    flush_plain()

    for s in order:
        report(s, by_sec[s], args.targets)
    body = [p for s in order if not exempt.search(s) for p in by_sec[s]]
    report("ALL (exempt sections left out)", body, args.targets)
    if body:
        rates(body)
    for k, v in front.items():
        print("%-30s %5d words in %d paragraphs or bullets" % (k, sum(len(words(l)) for l in v), len(v)))


if __name__ == "__main__":
    sys.exit(main())
