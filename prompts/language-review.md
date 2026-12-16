# Language review

Stage 6a of the [workflow](../WORKFLOW.md#stage-6a-language-review): every full rewrite gets a
language review before anyone reads it. It has two parts, run in order: a pass by the
orchestrator against the paper's language-violations record (part A), then an independent review
by a model from a different vendor than the writer, in a fresh context (part B). Current models are in
the [README's model roles](../README.md#model-roles); paste the paper's
[reviewer persona](../templates/reviewer-persona.md) at the top of part B. The findings of both are
triaged like a critic's ([apply-critique.md](apply-critique.md)).

Save everything for one draft in `style/language-reviews/<draft date>/`: the brief as sent, the
draft and record as attached, and each report.

## Part A. Language pass (orchestrator)

```
Read style/language-violations.md completely. Then read drafts/<date>/paper.md against it, family
by family, in this order: G grammar, M meaning and logic, T terms and words, S sentence shape
(sentence by sentence), then P paragraphs (paragraph by paragraph). Run each entry's Spot test.

For each hit, give: the location, the exact sentence quoted, the entry ID, whether it is an error
or a clarity point, and a fix no longer than the original unless it must add a missing word, actor
or definition. A fix keeps every claim, number,
citation and defined term, and must not commit another listed violation. Where several entries
hit one sentence, give one rewrite for the sentence. Where the only good fix changes a claim, mark
it [check] for the structure instead. Report slips that fit no entry as NEW, with a proposed
What and Spot.

Write the report to style/language-reviews/<date>/pass-a.md.
```

## Part B. Independent review (another vendor, fresh context)

Run it as a bare API call where you can ([`tools/llm_call.py`](../tools/llm_call.py)), with the
prompt below as the instruction and two files attached in full: `draft.md` (the draft) and
`record.md` (a copy of `style/language-violations.md`). A chat window in a fresh conversation
also works. Avoid running it inside a coding agent, whose harness is written for code, not prose.

```
You are an expert editor of research prose. Two files are attached:
- draft.md: a full draft of "<working title>", a <venue, article type> for <readers, e.g.
  computer scientists who are mostly not experts in this subfield>. <US/UK> spelling. Marks like
  [check: ...] are deliberate; ignore them.
- record.md: "Language violations", a growing record of types of English-language slip
  (families G grammar, M meaning and logic, T terms and words, S sentence shape, P paragraphs),
  each with a definition, a spot test, and examples with fixes.

Do not rewrite the paper. Produce one markdown report with four parts.

Part 1. New slips. Read draft.md sentence by sentence and report every English-language problem
that record.md does NOT already list as an example: grammar, unclear or wrong word choice,
missing words, ambiguous pronouns, misplaced modifiers, illogical connectives, overclaims carried
by wording, mismatched terms, register, sentences that need re-reading. For each: location, the
exact sentence quoted, the problem, the record entry it fits (ID) or "NEW", and a fix no longer
than the original. Be exhaustive; rank within each section by how much it would cost a reader.

Part 2. Disagreements. List any example in record.md that you think is not actually a violation,
is misclassified, or whose fix is wrong or introduces a new problem. Say why.

Part 3. Taxonomy gaps. Propose new violation types the record lacks (at most 12). Draw on
established writing frameworks and name the framework for each: for example Gopen and Swan's
reader-expectation approach (topic position, stress position, subject-verb separation), Joseph
Williams' principles of clarity (characters as subjects, actions as verbs, old-before-new
information, nominalizations), Steven Pinker's "curse of knowledge" and classic style, the US
Federal Plain Language Guidelines, the Chicago Manual of Style. For each new type give: ID
suggestion (next free in its family, or a new family), name, What, Spot test, and one or more
real examples from draft.md with fixes. Paraphrase frameworks; do not quote them at length.

Part 4. The five changes to the draft that would most improve its English, in order.

Do not mention model names or vendors in the report.
```

Attach files under distinct names (`draft.md`, `record.md`); the tool labels each file with the
path you give it.

Asking for disagreements (part 2) keeps the record honest: early versions of a record contain
fixes that change a claim or commit another slip, and a second reader finds them. Asking for
framework-based gaps (part 3) grows the record faster than waiting for slips to recur. Asking the
reviewer not to name models keeps the report usable as a plain editorial document.

## Short version

The first review of a paper uses parts A and B with the generic record copied from
[`templates/language-violations.md`](../templates/language-violations.md). For a quick read of a
short document (a cover letter, a statement), where a full review against the record is out of
proportion, use this shorter prompt instead, and add any new kind of slip it finds to the record.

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
10. Grammar: verbs used with the wrong preposition or object, agreement, pronouns with an unclear
    noun, misplaced modifiers, a list that drops part of what the sentence promised.

Rank findings by how much each would cost a reader. End with the five changes that would improve
the draft most.

DRAFT:
<paper.md>

TERMINOLOGY (for checking consistency):
<terminology.md, or its term list>
```
