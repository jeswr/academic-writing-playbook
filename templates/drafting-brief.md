# Brief: full rewrite of "<working title>", <date>

<!-- The orchestrator fills this in and hands it to the writer model, run at its highest effort.
     Save it beside the draft it produces: drafts/<date>/BRIEF.md. -->

You are writing the next full draft of <authors>' <venue, article type> "<working title>", from
scratch. <When the author reads it, and what happens next, e.g. "The author reads it tomorrow
morning; after their comments it goes to the co-author on Monday.">. Write the best, tightest
draft you can.

All paths are under `<paper folder>`. <Any file-system cautions, e.g. network mounts: re-read a
file about ten seconds after writing it.>

## Goals (verbatim from `goals.md`)

<!-- Paste goals.md here in full. Every brief carries it, so the writer and every reviewer judge
     the draft against the same aims. -->

## Read first, in this order, completely

You get the master documents only. **There is no earlier draft to read**, and you must not look
for one: every fact, number, quotation and reference is in the files below.

1. `goals.md`. What the paper must achieve. Every paragraph serves a goal.
2. `structure.md`. The source of truth for content. The decision log at the top wins over the
   outline below it wherever they conflict. Entries marked DECIDED are settled. For OPEN or
   PROPOSED entries, take the recommendation stated there.
3. `skeleton.md`. The paragraph plan. Write one paragraph per unit, in order, covering its key
   points with the evidence named, and define each first-use term where the unit says. Key points
   are notes: write your own sentences.
4. `raw-context/comment-register.md`. Every comment and how it was treated. Each handled row
   must be visible in your text; each open row follows the recommendation given there.
5. `style/style-guide.md`, including every appendix (the calibration example and the author's
   cuts). Follow its rules and run its sharpening pass on every paragraph before you finish.
6. `style/terminology.md`, the glossary master. Use its terms exactly: define each once at the
   first use it records, then reuse it.
7. `style/forbidden.md`. Run every diagnostic on your text and apply the transformation for each
   hit.
8. `style/language-violations.md` and `style/language-reviews/<previous date>/`. Every sentence
   you write must be free of the violations they list.
9. `style/tightenings.md`. Apply every entry.
10. `raw-context/author-edits.md`. The author's own wordings. Where one fits, use it verbatim or
    with minimal change (venue spelling).
11. `stable-text.md`. Copy each passage byte for byte into the unit it names. Change nothing in
    it, not even spelling.
12. `style/venue-requirements.md`.
13. `evidence/`: the source of every number, result and quotation. As needed:
    `raw-context/literature.md`, `raw-context/sources-index.md`.

## What changed since the last draft

<!-- The headline points only, each pointing to its decision-log entry. Examples:
     - Concision first (D22 and the author's edits): no scaffolding, no signposts, no narration of
       tables; section openings run two to four sentences.
     - Section 4 now opens with ... (D16).
     - "<old term>" becomes "<new term>" everywhere (D23). -->

- 

## Venue constraints

- <Page or word target. Aim for a range; never pad to reach it.> Run `tools/check_lengths.py` and
  report the counts.
- <Title rule.>
- <Reference cap, ordering and numbering. Where other web sources go (online supplement).>
- <Required statements, as separate files.>
- <Generality: how to show the case is one instance of a wider pattern.>

## Rules that never bend

- Stay within every unit's word allocation and every section's budget in `skeleton.md`; they are
  hard limits, checked with `tools/check_budget.py`. Length is never a plus: a sentence that adds
  no fact, rule, definition or result is cut.
- <Names, clients or results that must never appear.>
- <Venue spelling throughout, including in the author's verbatim text.>
- No `[cite: ...]` placeholders. Every source named is a formatted reference. Use
  `[check: reason]` only for a fact you could not confirm.
- Never count problems; name them.
- Do not invent numbers, quotations or references. Take them from `evidence/`, the structure,
  the skeleton or the raw-context files. Verify any new reference with a lookup tool; mark
  anything unverified with `[check]`.
- A gap you cannot fill gets `[Waiting for: <what>]`, never a guess.

## Output

Write to `drafts/<date>/`:

1. `paper.md`: the draft, with each paragraph preceded by its skeleton unit ID as an HTML comment
   (`<!-- U3.2 -->`), in this layout: `# Title`, author line,
   `## Abstract`, `## Key points`, numbered `##` sections, figure placeholders and captions as `>`
   blocks, tables in pipe syntax, `## References`.
2. <`online-supplement.md`: the web sources, cited as [S1], [S2], ...>
3. <`statement.md`: any required statement, within its word limit.>
4. `notes.md` ([template](draft-notes.md)): (a) the length-script output; (b) every OPEN point
   where you took the recommendation, one line each; (c) every `[check]` mark; (d) which of the
   author's wordings you reused; (e) anything the author must decide; (f) a coverage line for
   every skeleton unit and every handled comment-register row: reflected, partly or missing.

The author may still be commenting while you write; new decision-log entries can appear. Reread
`structure.md` just before you finish and apply anything new.

Work at your highest effort. Before finishing, reread the whole draft: against the style guide's
checklist; against `style/language-violations.md`, sentence by sentence; against the move template
in `structure.md`, move by move, for each parallel subsection; and as a reader of the venue who is
not an expert in the topic. Return a summary of at most 200 words: the
files written, the body word count, and anything the author must decide.
