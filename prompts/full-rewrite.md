# Full rewrite

Stage 6 of the [workflow](../WORKFLOW.md). The writer model generates the whole paper from the
structure, at its highest effort.

1. Fill in [`templates/drafting-brief.md`](../templates/drafting-brief.md) and save it as
   `drafts/<date>/BRIEF.md`.
2. Before launching, do any reads the writer cannot do itself. A writer running in the background
   usually has no browser: if a source page is blocked from its environment, read it in the main
   session and save the text where the writer can open it.
3. Launch the writer with:

```
Read drafts/<date>/BRIEF.md and follow it exactly. Work at your highest effort. Write the draft
from scratch from the structure; use the previous draft only as a store of facts, numbers,
quotations and references. When you finish, return the summary the brief asks for.
```

4. When it returns:
   - run `python3 -I tools/check_lengths.py drafts/<date>/paper.md` and `tools/searches.sh
     drafts/<date>/paper.md`, and compare with the brief's targets;
   - read `notes.md`, especially the decisions it leaves for the author;
   - publish the draft (a new version or tab in the shared document, and the public paper page if
     there is one);
   - tell the author it is ready, with the link, the word count and the decisions they need to
     make.

Never patch a content problem in the new draft by hand. Record it in the structure for the next
regeneration. Small mechanical fixes (a broken reference number, a typo) are fine.
