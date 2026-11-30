# Language review

An independent read of the wording, from a model from a different vendor than the writer (we used
GPT-6.1 Sol and GPT-6.2 Astra, run separately). Use it once or twice per draft when clarity or
concision is the concern. The findings are triaged like a critic's
([apply-critique.md](apply-critique.md)).

```
You are reviewing the language of a research paper draft for <venue>, whose readers are computer
scientists who are mostly not experts in this paper's subfield. Do not rewrite the paper. Report
specific problems, each with the exact sentence quoted and a suggested fix no longer than the
original unless the fix adds a missing definition.

Look for:
1. Unclear words: jargon or coined phrases a non-expert would not understand ("contact limits"
   where "spending limits" is meant); terms used before they are defined.
2. Redundancy: clauses that say the same thing twice; sentences that repeat an earlier point;
   facts stated in more than one place (give every location).
3. Sentences that need very careful reading or missing context to make sense.
4. Two ideas joined in one sentence that should be split; a claim split from its own reason that
   should be joined.
5. Vague words where a specific noun, number or mechanism belongs ("significant", "robust",
   "this", "things").
6. Negative framings ("not X but Y", "nothing lets ...") where a direct statement would be clearer.
7. Announcing or signposting sentences that carry no content.
8. Inconsistent terms: one concept under two names.
9. Register: conversational asides, slogans, rhetorical questions, blog-like phrasing.

Rank findings by how much each would cost a reader. End with the five changes that would improve
the draft most.

DRAFT:
<paper.md>

TERMINOLOGY (for checking consistency):
<terminology.md, or its term list>
```
