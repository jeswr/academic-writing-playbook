# Build the style files

Stage 5 of the [workflow](../WORKFLOW.md). Give this to the writer model at its highest effort
once the structure is agreed and at least one draft (or the previous version of the paper) exists
to diagnose.

```
Build three style files for "<working title>", for <venue, article type>, from the templates in
templates/: style/style-guide.md (from venue-style-guide.md), style/terminology.md and
style/tightenings.md.

Inputs:
- structure.md (content and decided terms);
- the latest draft, drafts/<date>/paper.md (the text to diagnose);
- raw-context/author-edits.md (the author's own wording and cuts: these seed tightenings.md and
  set the calibration example);
- style/venue-requirements.md;
- rules/prose-rules.md and rules/editing-module.md (the general rules these files sharpen).

Style guide:
1. Find 10 to 15 articles published in <venue> in the last three years, preferably ones whose
   authors' versions are on arXiv in HTML. Confirm each is the published article (journal
   reference, DOI, or arXiv comment). Prefer articles of the same type as ours.
2. Measure each, and the draft, with tools/check_lengths.py (body text only). Record medians and
   ranges.
3. Record what the articles do: openings, where the thesis appears, signposting, paragraph and
   sentence shape, how terms are defined, use of "we", headings, captions, hedging, numbers.
4. Diagnose the draft against the sample. Name the repeated facts with every location.
5. Write rules R1 to R28 from prose-rules.md, adapted to this paper, each with a check and
   before-and-after pairs quoted from the draft. Set the targets from the sample.
6. Add a table reconciling the author's standing rules with the sample: which wins, and how.
7. End with the checklist and the searches.

Terminology:
- Every concept the draft discusses more than once: one term, one definition, where it is
  defined, the citation, and every variant the draft uses ("Use instead of"), with counts.
- Look for established terms that could replace our home-grown wording; propose each with its
  source, verified with a lookup tool.
- List words with two senses, one verb per relation, and open term decisions, each with a
  recommendation.

Tightenings:
- Start from the generic entries in the template and the author's own edits.
- Replace generic examples with real sentences from the draft. Add an entry for every wordy
  pattern that recurs at least twice. Each entry has Find, Replace with, Example and Condition.
- List what must not be tightened.

Language violations:
- Start from templates/language-violations.md. Keep its IDs.
- Read the draft against each entry and replace invented examples with real sentences from the
  draft wherever the draft commits the slip, each with its location and a fix that keeps the
  claim.

Rules: every "after" illustrates one rule and adds no fact. Mark anything taken from a search
excerpt rather than the page itself as "(excerpt)". Return a short summary and the list of term
decisions the author must make.
```
