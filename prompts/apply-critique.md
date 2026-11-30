# Apply a critique

Pass 5 of the [editing module](../rules/editing-module.md). Give this to the editing model with the
critic's report, the revised section, the claim ledger and the paper's style files.

```
Below is a cold critic's report on a section of my paper, the section itself, and its claim ledger.
Follow the editing module's hard constraints: add no claim, number or citation; label every change
with a rule code; never weaken a limitation.

Sort each finding into exactly one group:
(a) Fix now: a rule violation or overclaim that the text itself shows. Make a labelled edit.
(b) Needs a fact from me: write an [AUTHOR: ...] question. Do not guess the answer.
(c) Reject: one line saying why (the critic misread the text, or asks for something out of scope).

Never accept a suggestion that adds a claim.

Output:
1. A table of findings: finding (quoted), group, action or reason.
2. The revised section.
3. A change log: Original | Revised | Rule.
4. The numbered [AUTHOR: ...] questions.
5. Whether another critic round is needed: yes if any overclaim or deletable sentence remains
   that is more than trivial.

CRITIC REPORT:
<report>

SECTION:
<section>

CLAIM LEDGER:
<ledger entries for this section>
```

During the content phase, use the same triage but send group (a) items to the structure or style
files instead of editing the draft: the next draft is regenerated.
