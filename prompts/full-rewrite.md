# Full rewrite

Stage 6 of the [workflow](../WORKFLOW.md). The writer model generates the whole paper from the
structure, at its highest effort setting, every time. The writer can run as a session or
subagent, or as one bare API call with the brief as the instruction and the files attached
([`tools/llm_call.py`](../tools/llm_call.py)); a bare call keeps a coding harness out of the
prose. A bare call returns one response and cannot reread files or run scripts. For one, change
the brief's Output section to ask for every output file in that response, each under a marked
heading; the orchestrator then splits the files, runs the length checks, and checks whether
`structure.md` changed after the call started. If it did, it runs a second, smaller call that
applies the new entries.

1. Audit the masters ([workflow](../WORKFLOW.md#master-documents)): every comment-register row
   handled, open or superseded; every decision in the skeleton; every skeleton term in the
   glossary. Then fill in [`templates/drafting-brief.md`](../templates/drafting-brief.md), with
   `goals.md` pasted in verbatim, and save it as `drafts/<date>/BRIEF.md`. Give the writer no
   path to an earlier draft.
2. Before launching, do any reads the writer cannot do itself. A writer running in the background
   usually has no browser: if a source page is blocked from its environment, read it in the main
   session and save the text where the writer can open it.
3. Launch the writer with:

```
Read drafts/<date>/BRIEF.md and follow it exactly. Work at your highest effort. Write the draft
from scratch from the master documents it lists. Do not read any earlier draft; take every fact
from evidence/ and the masters, and copy stable-text passages byte for byte. When you finish,
return the summary the brief asks for.
```

   While it runs, keep recording the author's new comments in `structure.md`; the brief tells the
   writer to reread it before finishing.
4. When it returns:
   - run `python3 -I tools/check_lengths.py drafts/<date>/paper.md` and `tools/searches.sh
     drafts/<date>/paper.md`, and compare with the brief's targets;
   - read `notes.md`, especially the decisions it leaves for the author;
   - check the draft against the masters: every decision and handled register row reflected,
     every stable-text digest unchanged; anything missing goes back into the masters;
   - run the language review ([language-review.md](language-review.md)), apply the triaged
     findings and grow the language-violations record;
   - publish the draft (a new version or tab in the shared document, and the public paper page if
     there is one);
   - tell the author it is ready, with the link, the word count and the decisions they need to
     make.

Then run the blind review ([blind-review.md](blind-review.md)) and the revision
([revise-within-budget.md](revise-within-budget.md)) before the language review: Stage 6 of the
workflow. One writer only: two writers with a merge were withdrawn in 1.6.0.

Never patch a content problem in the new draft by hand. Record it in the masters for the next
regeneration. Small mechanical fixes (a broken reference number, a typo) are fine.
