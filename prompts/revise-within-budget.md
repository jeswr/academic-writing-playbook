# Revise within budget

Step 4 of the [write, review, revise loop](../WORKFLOW.md#stage-6-write-review-revise). Run it
with the writer that wrote the draft, in a fresh session, with the same masters, the draft and the
review. Give it no earlier draft than the one under review.

```
Inputs: the masters (facts.md or skeleton and evidence, the glossary, the forbidden-wording
checklist), the word budget per section, draft.md and review.md.

Apply each finding, or reject it with a one-line reason in revision-notes.md. A finding that
would change a claim, a number or a decision goes to revision-notes.md as a question for the
author; do not apply it.

The revised text must stay within each section's budget and be no longer than draft.md. Pay for
every clarification with a cut elsewhere in the same section: a restatement, an announcement, a
second example. Add no claim, number or citation that the masters do not hold.

Write revised.md and revision-notes.md (finding number, applied or rejected, reason, words
added and cut).
```

Then the orchestrator runs the [budget check](../tools/check_budget.py) against the budget and
the previous draft, and [`check_conservation.py`](../tools/check_conservation.py) on the draft and
the revision. A revision that fails either goes back once with the check's output. Stop after two
review rounds: in our use, later rounds added words faster than they removed problems.
