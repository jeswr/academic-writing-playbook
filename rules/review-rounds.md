# Review rounds

A review round takes one published draft, collects every kind of feedback on it, and folds each
item into the file where it belongs. The draft itself is never patched during the content phase:
the next draft is regenerated from the updated structure ([workflow, Stage 6](../WORKFLOW.md#stage-6-write-review-revise)).

## Who reviews, and how

| Reviewer | When | How | Output |
|---|---|---|---|
| The author | Every draft | Comments and suggested edits in the shared document | Comments; hand edits |
| Co-authors, supervisors | Milestone drafts | Meeting, document comments | Feedback logged verbatim |
| Blind reviewer (another vendor's model) | Every draft, before revision | [prompts/blind-review.md](../prompts/blind-review.md) under the [reviewer persona](../templates/reviewer-persona.md), in a fresh context, not told who wrote the text | Findings with replacement text or "delete"; the writer revises within budget |
| Cold critic (another vendor's model) | Wording phase, per section | [prompts/cold-critic.md](../prompts/cold-critic.md) in a fresh chat | A ranked report; no rewrites |
| Orchestrator's language pass | Every full rewrite, before publishing | [prompts/language-review.md](../prompts/language-review.md), part A, against the language-violations record | Every hit, by record entry, with a fix |
| Language reviewer (another vendor's model) | Every full rewrite, after the orchestrator's pass, before publishing | [prompts/language-review.md](../prompts/language-review.md), part B, in a fresh context, as a bare API call where possible | New slips, disagreements with the record, missing types, top five changes |
| Writer's self-review | Every draft, before it is handed over | Reread against the style guide checklist, the language-violations record (sentence by sentence) and the move template, then as a non-expert reader from the venue | Notes in `notes.md` |

### Why a different vendor

The writer and the critic must not share blind spots. A model reviewing text written by its own
family tends to accept the same overclaims and the same favourite constructions, and rates its
own family's text more highly ([Wataoka et al., 2024](https://arxiv.org/abs/2410.21819)). Up to
version 1.5.0 we ran the writer on Claude and the critics on GPT; since 1.6.0 GPT writes and
Claude reviews (the [README's model roles](../README.md#model-roles)). Either direction works; the
reviewer is always the other vendor, and is not told which model wrote the text.

Run the critic in a **fresh chat** with only the facts and the section. A critic that has seen the
drafting conversation inherits its assumptions.

Where you can, send reviews as a **bare API call** rather than through a coding agent: the
agent's harness surrounds the model with instructions written for code. A full language review of
a 6,000-word paper cost about one US dollar in our runs. Log the tokens and cost of every call
([`tools/llm_call.py`](../tools/llm_call.py) does this), so a fixed budget can be planned in
rounds.

## Folding feedback in

| Input | Destination | Form |
|---|---|---|
| A comment that changes content, scope or framing | `structure.md` | A new decision-log entry, or an edit to a content point, made as a **suggestion** the author accepts |
| A comment on a term ("is there a better term for this?") | `style/terminology.md` | A new row or an OPEN decision with a recommendation |
| The author's own rewording | `raw-context/author-edits.md` | Verbatim, with date and location |
| A passage the author rewrote to show the target style | The style guide's calibration example | Verbatim, with the author's remark |
| A wordy pattern the author cut, or one that recurs twice | `style/tightenings.md` | A new entry with example and condition |
| Co-author or supervisor feedback | `raw-context/`, then the top of the decision log | Verbatim log first; then numbered decision entries that win over the outline |
| Critic or reviewer findings | Triage first (below) | Accepted items go to the structure or style files |
| A kind of English slip not yet in the record, or a reviewer's correction to the record | `style/language-violations.md` | A new entry (What, Spot, example, fix), or a corrected one; never renumbered |
| The full list of slips found in one draft | `style/language-reviews/<date>/` | The reports as written; the next writer reads them |
| A formatting preference for a shared document | `style/formatting-<document>.md` | The preference, with the author's words and the date |
| A comment that arrives while a rewrite is running | `structure.md`, at once | A new decision-log entry; the writer rereads the structure before it finishes |

Then regenerate (Stage 6), publish, and start the next round.

## Triage of model findings

Sort every finding from a critic or language reviewer into one of three groups
([prompts/apply-critique.md](../prompts/apply-critique.md)):

- **(a) Fix now.** A rule violation or overclaim that the text itself shows. During the content
  phase, record it in the structure or style files; during the wording phase, fix it with a
  labelled edit.
- **(b) Needs a fact from the author.** Turn it into an `[AUTHOR: ...]` question. Never guess the
  answer.
- **(c) Reject.** One line saying why: the critic misread the text, or asks for something out of
  scope.

The language review before publishing (Stage 6a) is the one exception to "never patch the draft":
its accepted wording fixes are applied to the new draft at once. Content findings still go to the
structure.

Never accept a suggestion that adds a claim. A critic's job is to find what is wrong, not to write
the paper.

## Handling comments in a shared document

- Before writing a new draft into any shared document, check it for comments. If any are not yet
  addressed, tell the author first, so they are handled rather than overwritten.
- Make every change the author asks for in a comment as a **suggestion**, never as a direct edit,
  so the author keeps control of the text.
- Keep each suggestion no longer than the text it replaces, unless the comment asks for more.
- Reply to each comment in two or three sentences: what changed and where, or why not.
- When a comment is answered by a later regeneration rather than an edit, say so in the reply and
  name the decision-log entry.

## Recording decisions

Every ruling gets a decision-log entry in the structure ([template](../templates/structure.md)):

- a number (D1, D2, ...), never reused;
- a status: **DECIDED** (the author ruled; quote and date the ruling), **PROPOSED** (a
  recommendation awaiting the author), or **OPEN** (two live candidates; the writer follows the
  stated recommendation until the author rules);
- what it changes, in enough detail that a writer starting cold can apply it.

When the author changes their mind, mark the old entry SUPERSEDED with a pointer to the new one.
An example is in [`examples/decision-log-entry.md`](../examples/decision-log-entry.md).

## Ending the loop

The content phase ends when a review round produces no new content decisions, only wording
comments. Switch to the [editing module](editing-module.md) for the wording phase. During the
wording phase, rounds use the cold critic per section until its lists of overclaims and deletable
sentences are empty or trivial; then the author reads each section aloud.
