# Merge two drafts (withdrawn)

> **Withdrawn in 1.6.0 (16 December 2026).** Judged merges of two writers' drafts made text
> longer and less informative per sentence. Use the
> [write, review, revise loop](../WORKFLOW.md#stage-6-write-review-revise) instead. This prompt
> is kept so that papers whose logs cite it still make sense.

Stage 6c of the [workflow](../WORKFLOW.md). Use it when two writers from different vendors have
written from the same masters and content has settled. Every paragraph of both drafts carries its
skeleton unit ID (`<!-- U3.2 -->`).

## 1. Judge (run once per vendor, each in a fresh context)

For each unit, the orchestrator randomises which draft is X and which is Y, and records the key.

```
You are judging two candidate paragraphs (or paragraph runs) for one unit of a research paper.
Attached: goals.md, the skeleton unit (its job, goal, decisions, key points, evidence, first-use
terms), the decision log, the glossary and the forbidden-wording checklist, and the full text of
both drafts for context.

For each unit listed, return one row: unit ID | X, Y or combine | if combine, which sentences to
take from each | one-line reason.

Judge in this order, and stop at the first criterion that separates them:
1. Correct against the evidence and the decisions (a wrong number or an overclaim loses).
2. Serves the unit's goal for a reader of <venue> who is not an expert in the topic.
3. Covers the unit's key points, and defines its first-use terms.
4. Breaks fewer rules in the checklist and the glossary.
5. Says the same in fewer words.
6. Joins its neighbours in the other draft without repeating them.

Choose combine only when each candidate has something the other lacks that matters under 1 to 3.
Do not rewrite anything. Do not prefer a candidate for its position or its length alone.
```

## 2. Reconcile

The orchestrator un-blinds both judges' tables into `drafts/<date>-merge/merge-table.md`:

| Unit | Judge 1 | Judge 2 | Decision | Reason |
|---|---|---|---|---|

Agreement stands. On disagreement, decide with a reason and list those rows first for the author.

## 3. Assemble and write combined units

Copy the chosen paragraphs byte for byte, in skeleton order, with a script. For each *combine*
unit, a writer gets both candidates, the unit and the judges' notes:

```
Write the paragraph for unit <ID> from these two candidates. Keep their sentences where they
serve; take from each what the notes name. Add no claim, number or citation that neither
candidate has. Follow the glossary and the forbidden-wording checklist.
```

## 4. Seam pass

```
Edit only the joins of this merged draft. Allowed: transitions between units from different
drafts; one term per concept against the glossary; moving a definition to the first use of its
term; cross-references, numbering, and figure and table references; deleting a fact stated a
second time (keep its first statement unless the skeleton places it later). Not allowed: any new
claim, number or citation, or rewording a sentence for style. Log every change in seam-log.md as
unit | before | after | rule code.
```

## 5. Check

Run the masters coverage check, the language review, a cold critique from the vendor that did
not run the seam pass, and the length script, as for any draft.
