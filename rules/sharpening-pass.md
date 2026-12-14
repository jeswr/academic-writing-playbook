# The sharpening pass

The sharpening pass makes one section as short as it can be with the same meaning. It is
mechanical: meaning is a written ledger, every cut is tested against the ledger, and the pass ends
on a stated condition. It is passes 1 to 3 of the [editing module](editing-module.md) made
stricter.

The module's hard constraints apply: add no claim, number or citation; label every change with a
rule (R-codes in [prose-rules.md](prose-rules.md)) or a words-to-cut entry ID; never weaken a
limitation; do not rewrite a section in one sweep. A sentence may get longer to add a number, a
scope or a limitation, the one definition and citation of a term (R2, R6), or one connective
(R20). The section as a whole never gets longer.

## When, and in what order

Run the pass after a section's content is fixed and before any cut for length or references.

Order: the argument sections first, in paper order. Then any story or narrative sections, with
steps S2, S4 and S5 only (story detail is cut by the author, not by this pass). Then captions and
tables. Then the key points. The abstract comes last, because it restates the body and must use
the body's final wording.

Inputs: the section; the structure's points for it; the terminology document; the words-to-cut
list; the author-edits log; [`tools/check_lengths.py`](../tools/check_lengths.py).

## What must never be cut

The protected items. The ledger lists each one in the section.

1. **Claims.** Every statement that could be false, including each limitation.
2. **Conditions and scope.** Every "if", "only if", "unless", "when", "until" and "where" clause.
   Every quantifier and modal: every, each, all, no, none, only, most, some, often, usually,
   typically, almost, about, may, can, cannot, must, should. Every scope phrase ("in 223 runs",
   "in the test environment", "with model X", "against the baseline").
3. **Numbers**, each with its unit, denominator and spread.
4. **Citations**, each with the statement it supports.
5. **Defined terms** the section uses, and the one definition of any term defined in it.
6. **Fixed wording**: quotations, `[check: ...]` marks, text the structure keeps word for word,
   wording the author typed.
7. **Names the examples rule requires**: the running example's names, and the "For example," that
   introduces an outside case.

Never changed by tightening, even where a shorter form exists:

- a modal, quantifier or hedge into a flat statement ("can limit" does not become "limits");
- a claim's strength, in either direction: "is consistent with", "is associated with",
  "predicts", "contributes to", "causes" and "demonstrates" are different claims, and an edit
  never moves a claim from one to another;
- the tense or verb that separates what exists, what is proposed and what is speculative;
- "tested" into "proved", or "one study" into "studies";
- the direction or the two ends of a comparison;
- a connective that states a logical relation;
- articles and other function words: no telegraphic prose.

## S0. Write the ledger

Before changing a word, list for the section, numbered:

- **C**: each claim in one line, with its evidence (a citation, a table, a section, or none);
- **Q**: each condition, quantifier, modal and scope phrase, with the claim it limits;
- **N**: each number, with unit, denominator and spread;
- **R**: each citation, with the claim it supports;
- **T**: each defined term used, and where its definition is;
- **K**: each quotation, `[check: ...]` mark and protected passage.

Record the counts and the section's word count. Flag a paragraph with no C line or with two
unrelated ones (R19).

## S1 to S7, in order

**S1. Section and paragraphs (R18, R19, R22, R8).**
1. Does the first sentence state what the section establishes? If not, write it from the
   structure's purpose line.
2. Write each paragraph's point in 12 words or fewer. No point: propose deletion. Two points:
   split.
3. Is every ledger item of a paragraph also stated earlier in the paper? Then keep the earlier home
   and replace the paragraph with a pointer of at most six words, or delete it.
4. Attach each one- or two-sentence paragraph to the paragraph whose point it supports, unless it
   is the section's one transition.

**S2. Sentences (R7, R9).** For each sentence, act on the first test that fires:
1. It holds no ledger item: delete it. Look first at sentences under 12 words and at sentences
   containing "section", "below", "above", "following", "this article", "step", "remains",
   "exist", "shows" or "names".
2. All its ledger items appear earlier in the section: delete it, or keep only the new item.
3. It only sets up the next sentence: move its one piece of content into that sentence.
4. It opens with "Nothing", "What is missing is", "There is", "There are" or "It is": recast it
   with its real subject.

**S3. Terms (R1 to R6).** For each noun phrase of three or more words, and for each "Use instead
of" entry in the terminology document: if the phrase describes a defined term, replace it with the
term. Confirm each definition appears once, at first use. Gloss each standard at first mention
only. If two words might name two concepts ("accountable", "liable"), do not merge them: ask.

**S4. Phrases (words-to-cut list).** Apply the dictionary one group at a time. For each hit, make
the replacement unless the entry's condition forbids it. When an unlisted wordy pattern turns up
twice, add an entry.

**S5. Words.** In each remaining sentence, try these deletions in order, one at a time: (1)
emphasis words (very, own, itself, at all, just, simply); (2) time padding (today, already, now,
then, also, still); (3) one member of a redundant pair; (4) a relative clause that repeats the
definition of its noun; (5) a prepositional tail the context already gives; (6) a noun built from
a verb, replaced by the verb. Keep a deletion only if every ledger item is intact and the sentence
still has its subject, verb, articles and connective.

**S6. Rejoin (R20, R21).**
1. For each sentence now under ten words: if it is the reason, condition or consequence of a
   neighbour, join the two with one connective.
2. For each pair of adjacent sentences, name the relation. If it is not plain sequence, state it
   with one connective, or reorder so the sentence opens with known information.
3. Run the length script and compare with the targets. For each miss, find the cause the targets
   name. Never pad.

**S7. Verify.** Without looking at the old ledger, write the ledger of the sharpened text. Compare.
- An item is missing or changed: restore its original wording.
- An item moved to another section or a caption: log the move.
- An item is new: remove it. The pass adds no claim.

## When to stop

A section is done when all three hold:

1. a complete run of S2 to S5 changes nothing;
2. the S7 ledger matches the S0 ledger item for item, apart from logged moves;
3. the length measures meet the targets, or each miss is explained in the log.

Run S2 to S7 at most three times. After the third run, list what remains as questions for the
author.

Stop cutting inside a sentence when the next cut would change a ledger item; remove a subject,
verb, article or connective; put a shorter word in place of a defined term; make a pronoun
ambiguous; or turn a modal or hedge into a flat statement.

## The log

For each section, record:

- words before and after, and words per claim before and after;
- ledger counts before and after;
- each sentence deleted, quoted, with the test that removed it;
- each term standardised;
- each words-to-cut entry applied, by ID, and each new entry added;
- each item moved, with its new place;
- questions for the author, numbered, as `[AUTHOR: ...]`.

A worked example is in [`examples/sharpening-pass-worked-example.md`](../examples/sharpening-pass-worked-example.md).
