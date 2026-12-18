# Blind review

Step 3 of the [write, review, revise loop](../WORKFLOW.md#stage-6-write-review-revise). Run it
with a model from a **different vendor** than the writer, in a fresh context, as a bare API call
where possible ([`tools/llm_call.py`](../tools/llm_call.py)). Do not tell the reviewer which model
wrote the text, and give it no earlier draft. Paste the paper's
[reviewer persona](../templates/reviewer-persona.md) first.

```
<reviewer persona, verbatim>

Inputs: facts.md (or the skeleton and evidence: the complete required content), the word budget
for each section, and draft.md, written from them. Write review.md: a numbered list of findings,
most serious first. Each finding gives the location (quote the first words), the problem in one
line, and the fix as exact replacement text or "delete".

Look for, in this order:
1. Correctness: a fact missing, wrong or weakened; a claim the facts do not contain; a claim
   stronger than its evidence; a requirement attached to the wrong rule.
2. Clarity: a sentence a reader must read twice; an undefined term; a buried point; a long noun
   stack or nested clause. Give the clearer sentence.
3. Precision: a vague word, an ambiguous scope, "it" or "this" with two candidates.
4. The case (prose rules R35 to R39): the problem would vanish with a stronger version of the
   obvious approach and the text does not say why it would not; novelty not stated against named
   work; a list with no reason for its items; a guarantee mixed with its limits, or with no
   stated assumptions; a negative result hidden or missing.
5. Information per sentence: announcements, restatements, summaries, empty hedges,
   scene-setting, rationale stated twice, any proof or argument beyond a one-sentence consequence
   with a citation. Fix: delete, or a shorter sentence.
6. Duplication: every fact or explanation stated more than once. Give both locations and say
   where it belongs; elsewhere it becomes a short forward reference or nothing.
7. Negative framing: a sentence about what was not done, outside the limitations paragraph.
   Fix: state what was done, or move the limit to the limitations paragraph as future work.
8. Reimplementability: for each algorithm, procedure or rule set, name every term a reader
   would need defined to reimplement it.
9. Forbidden patterns: <the paper's forbidden-wording checklist, or its top entries>.

The writer must stay within the word budget, so every fix that adds words names a cut that pays
for it. No praise, no summary, no score.
```

Withhold the paper's AI-use statement from the reviewer, so it cannot tell which models wrote
the text, and tell it the statement was withheld so it does not report it as missing.

The reviewer reports; it never rewrites the text. Its findings go to the writer
([revise-within-budget.md](revise-within-budget.md)), and the orchestrator keeps them in
`drafts/<date>/review-r<n>.md`.
