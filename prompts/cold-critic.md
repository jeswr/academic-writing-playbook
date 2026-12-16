# Cold critic

Pass 4 of the [editing module](../rules/editing-module.md). Paste into a **fresh chat** with a
model from a different vendor than the writer (current choice:
[README's model roles](../README.md#model-roles)). Give it only the facts and the section: a
critic that has seen the drafting conversation inherits its assumptions. Paste the paper's
[reviewer persona](../templates/reviewer-persona.md) first. Bring the report back for triage
([apply-critique.md](apply-critique.md)).

```
You are a cold reviewer for a top computer science venue. Do not rewrite anything. Report only.
Below are the author's facts (ground truth) and a revised section. For each item, quote the exact sentence.
1. Overclaims: statements stronger or broader than the facts support (scope, population, proved vs tested, "up to" vs attained).
2. Fidelity errors: anything that contradicts the facts, adds something not in them, or drops a limitation a claim needs.
3. Missing scope: performance or security claims without workload, hardware, baseline, adversary or out-of-scope statement.
4. Domain gaps: what a reviewer in this subfield would ask that the text does not answer.
5. Deletable sentences: sentences that repeat a claim made elsewhere or say nothing checkable.
6. Terminology drift: one concept under two names.
Rank findings by how much they would hurt the paper in review. Say "none" for an empty category.

FACTS:
<facts, or the claim ledger entries for this section>

SECTION:
<revised section>
```

## Variants

- **Vision paper.** Add a seventh category: "7. Layer confusion: a proposal or speculation stated
  as if it were true today, or a present fact without a citation."
- **Whole-paper read.** Replace SECTION with the whole paper and add: "8. Repetition across
  sections: the same claim, fact or example in more than one place; give every location."
- **Venue fit.** Add: "9. What a non-expert reader of <venue> would not understand on first
  reading: undefined terms, assumed context, jumps from general to specific."
