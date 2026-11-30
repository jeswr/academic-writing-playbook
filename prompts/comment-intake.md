# Fold a review round in

Stage 7 of the [workflow](../WORKFLOW.md). Give this to the orchestrator after reviewers have
commented on a published draft.

```
Fold the review round on the draft of <date> into the paper's files. Do NOT edit the draft: the
next draft will be regenerated from the structure.

For each comment, reply and suggested edit on the draft:
1. Log it verbatim in raw-context/doc-comments.md with date, location and author, marked
   "not addressed".
2. Route it:
   - content, scope or framing → structure.md: a new decision-log entry or an edited content
     point, made as a SUGGESTION for the author to accept (never a direct edit). Quote the comment.
   - a term question or rename → style/terminology.md (row, or open decision with recommendation).
   - the author's own rewording → raw-context/author-edits.md, verbatim.
   - a passage the author rewrote to show the style they want → the style guide's calibration
     example, verbatim, with their remark.
   - a wordy pattern the author cut, or one seen twice → a new style/tightenings.md entry.
   - co-author or supervisor feedback → raw-context/feedback-<who>-<date>.md verbatim, then
     numbered decision entries at the top of the decision log.
3. Mark the comment "addressed in <file, entry>".
4. Reply to the comment in two or three sentences: what will change and where.

Then list: the decision entries added, the open questions for the author (each with a
recommendation), and whether the round is ready for regeneration.
```
