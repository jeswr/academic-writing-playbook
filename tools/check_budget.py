#!/usr/bin/env python3
"""Check a draft's words per section against a word budget, and against the previous draft.

Usage:
    python3 -I check_budget.py draft.md budget.txt [--previous earlier.md] [--skip REGEX]

The write, review, revise loop of WORKFLOW.md Stage 6 enforces length by count, not by a
reviewer's judgement: a draft stays within each section's budget, and a revision is no longer
than the draft it revises. This script makes that check.

budget.txt has one line per section, "<words> <heading>", and an optional "<words> TOTAL".
A heading matches a '#' (Markdown) or '=' (Typst) heading of the draft, ignoring case, leading
section numbers and surrounding markup. Lines starting with '#' in budget.txt are comments.

Words are counted on the text with HTML comments, Markdown or Typst markup characters, URLs and
the reference list removed. Text before the first heading counts towards TOTAL only. Sections
matching --skip (default: references or bibliography) are not counted.

Exit status is 0 when every section and the total are within budget and, with --previous, no
section and not the total grew; otherwise 1. Every miss is printed.
"""
import argparse
import re
import sys

HEADING = re.compile(r"^\s*(#{1,6}|={1,6})\s+(.*?)\s*$")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’\-.,/%]*")


def norm(title):
    title = re.sub(r"[*_`#=\[\]<>]", "", title)
    title = re.sub(r"^\s*(\d+(\.\d+)*|[A-Z](\.\d+)*)\.?\s+", "", title)
    return re.sub(r"\s+", " ", title).strip().lower()


def sections(path, skip):
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"https?://\S+", " ", text)
    counts, order, current, skipping = {}, [], None, False
    preamble = 0
    for line in text.splitlines():
        m = HEADING.match(line)
        if m:
            current = norm(m.group(2))
            skipping = bool(skip.search(current))
            if not skipping and current not in counts:
                counts[current] = 0
                order.append(current)
            continue
        if skipping:
            continue
        n = len(WORD.findall(re.sub(r"[|*_`#>\\]", " ", line)))
        if current is None:
            preamble += n
        else:
            counts[current] += n
    return counts, order, preamble + sum(counts.values())


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("draft")
    ap.add_argument("budget")
    ap.add_argument("--previous", help="the draft this one revises")
    ap.add_argument("--skip", default=r"^(references|bibliography)$")
    a = ap.parse_args()
    skip = re.compile(a.skip, re.I)

    budget, total_budget = {}, None
    for raw in open(a.budget, encoding="utf-8"):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        words, _, title = line.partition(" ")
        if title.strip().upper() == "TOTAL":
            total_budget = int(words)
        else:
            budget[norm(title)] = int(words)

    counts, order, total = sections(a.draft, skip)
    prev, prev_total = ({}, None)
    if a.previous:
        prev, _, prev_total = sections(a.previous, skip)

    failed = False
    print(f"{'section':<48} {'words':>6} {'budget':>6} {'prev':>6}")
    for title in order:
        b = budget.get(title)
        p = prev.get(title)
        flags = []
        if b is not None and counts[title] > b:
            flags.append(f"over budget by {counts[title] - b}")
        if p is not None and counts[title] > p:
            flags.append(f"grew by {counts[title] - p}")
        failed |= bool(flags)
        print(f"{title[:48]:<48} {counts[title]:>6} {b if b is not None else '-':>6} "
              f"{p if p is not None else '-':>6}  {'; '.join(flags)}")
    for title in budget:
        if title not in counts:
            print(f"budget names a section the draft lacks: {title}")
            failed = True
    flags = []
    if total_budget is not None and total > total_budget:
        flags.append(f"over budget by {total - total_budget}")
    if prev_total is not None and total > prev_total:
        flags.append(f"grew by {total - prev_total}")
    failed |= bool(flags)
    print(f"{'TOTAL':<48} {total:>6} {total_budget if total_budget is not None else '-':>6} "
          f"{prev_total if prev_total is not None else '-':>6}  {'; '.join(flags)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
