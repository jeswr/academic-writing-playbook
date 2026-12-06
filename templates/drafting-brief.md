# Brief: full rewrite of "<working title>", <date>

<!-- The orchestrator fills this in and hands it to the writer model, run at its highest effort.
     Save it beside the draft it produces: drafts/<date>/BRIEF.md. -->

You are writing the next full draft of <authors>' <venue, article type> "<working title>", from
scratch. <When the author reads it, and what happens next, e.g. "The author reads it tomorrow
morning; after their comments it goes to the co-author on Monday.">. Write the best, tightest
draft you can.

All paths are under `<paper folder>`. <Any file-system cautions, e.g. network mounts: re-read a
file about ten seconds after writing it.>

## Read first, in this order, completely

1. `structure.md`. The source of truth. The decision log at the top wins over the outline below
   it wherever they conflict. Entries marked DECIDED are settled. For OPEN or PROPOSED entries,
   take the recommendation stated there.
2. `style/style-guide.md`, including every appendix (the calibration example and the author's
   cuts). Follow its rules and run its sharpening pass on every paragraph before you finish.
3. `style/terminology.md`, including the updates at the end. Use its terms exactly: define each
   once at first use, then reuse it.
4. `style/language-violations.md`. Every sentence you write must be free of the violations it
   lists.
5. `style/language-reviews/<previous date>/`: the slips found in the previous draft. Where the
   new draft keeps a sentence those reviews flagged, fix it; never reintroduce a flagged pattern.
6. `style/tightenings.md`. Apply every entry.
7. `raw-context/author-edits.md`. The author's own wordings. Where one fits, use it verbatim or
   with minimal change (venue spelling).
8. `style/venue-requirements.md`.
9. `drafts/<previous date>/paper.md`, the previous draft. Use it as the store of facts, numbers,
   quotations and references. **Do not edit it into the new draft**: write fresh from the
   structure, then take facts from it.
10. As needed: `raw-context/doc-comments.md`, `raw-context/literature.md`,
   `raw-context/sources-index.md`.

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

- <Names, clients or results that must never appear.>
- <Venue spelling throughout, including in the author's verbatim text.>
- No `[cite: ...]` placeholders. Every source named is a formatted reference. Use
  `[check: reason]` only for a fact you could not confirm.
- Never count problems; name them.
- Do not invent numbers, quotations or references. Take them from the previous draft, the
  structure or the raw-context files. Verify any new reference with a lookup tool; mark anything
  unverified with `[check]`.

## Output

Write to `drafts/<date>/`:

1. `paper.md`: the draft, in the same layout as the previous one: `# Title`, author line,
   `## Abstract`, `## Key points`, numbered `##` sections, figure placeholders and captions as `>`
   blocks, tables in pipe syntax, `## References`.
2. <`online-supplement.md`: the web sources, cited as [S1], [S2], ...>
3. <`statement.md`: any required statement, within its word limit.>
4. `notes.md` ([template](draft-notes.md)): (a) the length-script output; (b) every OPEN point
   where you took the recommendation, one line each; (c) every `[check]` mark; (d) which of the
   author's wordings you reused; (e) anything the author must decide.

The author may still be commenting while you write; new decision-log entries can appear. Reread
`structure.md` just before you finish and apply anything new.

Work at your highest effort. Before finishing, reread the whole draft: against the style guide's
checklist; against `style/language-violations.md`, sentence by sentence; against the move template
in `structure.md`, move by move, for each parallel subsection; and as a reader of the venue who is
not an expert in the topic. Return a summary of at most 200 words: the
files written, the body word count, and anything the author must decide.
