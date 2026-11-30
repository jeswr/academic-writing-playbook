#!/usr/bin/env bash
# Grep a Markdown draft for patterns the prose rules flag.
# Usage: tools/searches.sh paper.md [--uk|--us]
# Every hit is a candidate, not an error: each group's allowed uses are in rules/prose-rules.md
# and templates/tightenings.md. Add paper-specific patterns (banned names, retired terms) to
# EXTRA below, or in a file named searches.local next to the draft (one "label|regex" per line).
set -u
f="${1:?usage: searches.sh paper.md [--uk|--us]}"
spelling="${2:---us}"

run() {
  local label="$1" rx="$2" n
  n=$(grep -o -i -E "$rx" "$f" | wc -l | tr -d ' ')
  printf '\n# %s (%s hits)\n' "$label" "$n"
  [ "$n" -gt 0 ] && grep -n -i -E "$rx" "$f" | cut -c1-200
}

run "Signposts and announcers (R7, R18; tightenings A, C)" \
  'In this (section|article|paper),? we|we will|as follows|This section (reports|describes|discusses)|step of the argument|(remains|exist|must be met)\.|Each (subsection|section|step|item|row) below'
run "Throat-clearing frames (R9; tightenings B)" \
  'What is missing is|It is worth noting|It should be noted|It is important to note|One aim of this|The aim is that|is the answer to'
run "Negative frames (R9; tightenings I)" \
  '\bNothing (in|lets|that)|nothing in|\bnot only\b|rather than'
run "Vague words (R14; tightenings K)" \
  '\bback(s|ed)?\b|(this|the) (property|approach|method)\b|\bthings?\b|\bsomething\b|of this kind|in its own way|\bgaps?\b|afterwards'
run "Inflated words (editing module C5)" \
  '\b(pivotal|crucial|cornerstone|comprehensive|leverage[sd]?|seamless(ly)?|landscape|foster|robust|novel|groundbreaking|paradigm shift)\b'
run "Vague quantities (P1)" \
  '\b(significant(ly)?|substantial(ly)?|a wide range|a number of|the majority of|many|most|large)\b'
run "Emphasis and time padding (tightenings G, M)" \
  '\b(very|really|quite|simply|clearly|indeed|actually|essentially|basically|of course|in fact|at all)\b|^Today|\. Today '
run "Padded phrases (tightenings H)" \
  'in order to|the fact that|due to the fact|is able to|prior to|in the event that|with regard to|in terms of|at this point in time|\butili[sz]e'
run "Counted problems (never count problems)" \
  '\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|[0-9]+) (problems|failures|gaps|challenges|issues)\b'
run "Placeholders (none allowed in a draft the author reads)" \
  '\[cite|\[TODO|TODO|TBD|XXX'
run "Dashes (venue style; most drafts here use none)" \
  '—|–'
run "Questions outside quotations (no rhetorical questions)" \
  '\?[^"”]*$'

if [ "$spelling" = "--us" ]; then
  run "British spelling (check false positives: arises, promise, otherwise, precise, surprise)" \
    '[a-z](ise|ised|ises|ising|isation|isations)\b|\b(behaviour|labelled|labelling|licence|centre|modelling|programme|whilst|favour|defence|catalogue|analyse|fulfil|colour)\b'
else
  run "US spelling" \
    '[a-z](ize|ized|izes|izing|ization|izations)\b|\b(behavior|labeled|labeling|center|modeling|program\b|favor|defense|catalog|analyze|fulfill|color)\b'
fi

printf '\n# Bare "model" (should be "language model" where ambiguous)\n'
grep -n -o -i -E '.{25}\bmodels?\b.{12}' "$f" | grep -v -i -E 'language[- ]models?|data models?|threat models?' | cut -c1-120

# Paper-specific searches: "label|regex" per line.
local_file="$(dirname "$f")/searches.local"
if [ -f "$local_file" ]; then
  while IFS='|' read -r label rx; do
    [ -z "$label" ] && continue
    case "$label" in \#*) continue ;; esac
    run "$label" "$rx"
  done < "$local_file"
fi
