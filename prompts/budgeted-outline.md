# Facts sheet and budgeted outline

Step 1 of the [write, review, revise loop](../WORKFLOW.md#stage-6-write-review-revise). Use it
when an existing text (a long draft, a specification, a section the author calls verbose) must be
rewritten shorter, and the masters do not yet hold every fact in it. For a paper whose skeleton
already holds every key point, skip the facts sheet and give each skeleton unit its word
allocation instead.

Run it with the writer model, in a fresh session. The output replaces the old text as the master:
the drafting session that follows never sees the old text.

```
Inputs in this folder: old.md (the current text of <document>), the decision log for it, the
rulings that apply across documents, keep.txt (labels and identifiers other documents cite) and
budget.txt (the word budget). Write two files.

facts.md: the complete content of the document as facts, with no prose to copy.
- Every claim, rule and requirement, grouped by section, each once, in the fewest words that keep
  it exact. For a specification, tag each requirement with its identifier and its keyword
  (MUST, SHOULD, MAY).
- Every definition (term and meaning), every table (as data, verbatim where exact values
  matter), every algorithm step, every identifier and constant.
- Examples: at most one per concept, and only where it shows something the rules alone do not.
- ## MOVE: every proof, security argument and long rationale, as facts, for a separate document
  (an appendix, a supplement or an informative security analysis). For each, give the
  one-sentence consequence that stays here and where the argument will live.
- ## DROP: what you leave out and why (restatement, rationale given elsewhere, scene-setting,
  history). No claim or requirement may be dropped.
- Keep every label and identifier in keep.txt.

outline.md: the headings in order. Under each, one line per paragraph or table: the facts it
carries and its word allocation. The allocations must sum to at most the number in budget.txt.
Every fact in facts.md is placed exactly once.

Reply with one line: the allocation total.
```

Then the orchestrator checks that every identifier in `keep.txt` and every requirement id in
the old text is placed or retired with a reason (a short script does this), and the author, or the
orchestrator where the author has delegated it, approves the outline before drafting.

**Setting the budget.** Set it before anyone writes, in words, per section. When the author says a
text is too long, start at about half its current length: in our use, a rewrite with no budget
cut only about a fifth, whichever model wrote it. Count tables, the abstract and appendices;
leave out the reference list.
