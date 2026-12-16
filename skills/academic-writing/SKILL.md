---
name: academic-writing
description: Use when drafting, restructuring, rewriting, editing, tightening or critiquing a research paper, a specification, or a section of one; routes the work through the academic writing playbook (goals and structure first, word budgets, one writer from master documents, blind cross-vendor review, revision within budget).
---

# Academic writing playbook

This skill applies the method in https://github.com/jeswr/academic-writing-playbook. If the
playbook is in the project (as a submodule, often `writing-playbook/`), read files from there;
otherwise fetch them from GitHub.

## First, work out which phase the paper is in

1. **Content and structure** (the claim, sections or evidence are still moving): changes go into
   the paper's `structure.md`, and full drafts are regenerated from it by the write, review,
   revise loop. Read `WORKFLOW.md` Stages 1 to 7.
2. **Wording** (content has settled; the author asks to edit, tighten, revise, cut or critique
   prose): read `rules/editing-module.md` completely and follow it exactly, with
   `rules/sharpening-pass.md` for line edits.
3. **References and length** (wording is settled): `WORKFLOW.md` Stage 9.

If unsure, ask the author which phase they are in. Do not polish prose while content is moving,
and do not raise length or reference-cap decisions before Stage 9.

## Files to read before writing anything

In the paper's folder, if they exist: `goals.md` (what the paper must achieve), `structure.md`
(the source of truth; its decision log wins over its outline), `skeleton.md` (the paragraph
plan), `raw-context/comment-register.md` (every comment and its treatment), `style/style-guide.md`,
`style/terminology.md` (the glossary master), `style/forbidden.md` (forbidden wording with
rewrites), `style/tightenings.md` (words to cut), `style/language-violations.md` (types of English
slip to avoid), `stable-text.md` (passages copied byte for byte), `evidence/`, and
`raw-context/author-edits.md` (the author's own wording; reuse it). If they do not exist
and the task is more than a one-off edit, offer to create them from the playbook's `templates/`.

## Rules that always apply

- Rewrite from the masters, never from the last draft. Record every comment in the comment
  register, change the masters (goals, structure, skeleton, glossary, forbidden wording, stable
  text), then regenerate the whole paper from scratch with the strongest writer model at its
  highest effort. Never give the writer an earlier draft; facts come from `evidence/` and the
  masters, and only stable text is copied verbatim. Afterwards check every decision and comment
  row against the new text.
- Every brief carries `goals.md` verbatim; reviews are judged against the goals.
- Write, review, revise (`WORKFLOW.md` Stage 6): set a hard word budget per skeleton unit before
  writing (for a long existing text or a specification, first a facts sheet and budgeted outline,
  `prompts/budgeted-outline.md`); one writer drafts from the masters; a model from another vendor
  reviews blind under the paper's reviewer persona (`templates/reviewer-persona.md`,
  `prompts/blind-review.md`); the writer revises (`prompts/revise-within-budget.md`), staying
  within budget and no longer than the draft; `tools/check_budget.py` checks it; at most two
  rounds. No judge and no merge of competing drafts.
- The orchestrator writes no text the author reads, not even a one-sentence fix: it goes to the
  writer and the review. Design-level questions go to the design model before anyone decides
  (README, Model roles).
- After each round of comments, ask whether the structure as a whole still serves the goals, and
  re-derive it from the goals when the paper talks around its point.
- Specifications: normative text states requirements only; proofs and security arguments go to a
  separate informative document, with a one-sentence consequence and a citation in their place.
  When paper, specifications, code and evidence change together, follow
  `rules/keeping-in-sync.md`.
- Add no claim, number or citation the author has not given. Never weaken a limitation.
- No `[cite: ...]` placeholders in a draft the author reads; unverified facts get
  `[check: reason]`. Verify new references with a lookup tool.
- One concept, one term (the terminology file decides). One idea per sentence; one point per
  paragraph, stated first. Plain words. Never count problems; name them.
- Changes the author asks for in a shared document go in as suggestions, never direct edits.
- After every full rewrite, before publishing, run the language review
  (`prompts/language-review.md`): a pass against `style/language-violations.md`, then a review by
  a model from a different vendor in a fresh context, as a bare API call where possible
  (`tools/llm_call.py`). Grow the record with every new kind of slip.
- Review and critique come from a model from a different vendor than the writer, in a fresh
  context, not told who wrote the text, with the reviewer persona at the top
  (`prompts/blind-review.md`, `prompts/cold-critic.md`); triage findings with
  `prompts/apply-critique.md`. Length is never a plus.
- Outside writing skills and review tools only report: their findings go into the masters, their
  scores are ignored, and none writes or rewrites a draft. Which ones, and where:
  `rules/outside-tools.md`.
- Publish every working draft where reviewers can read and comment on it. Check a shared document
  for open comments before writing to it, and tell the author about them; add a new tab or
  version, never replace one.
- Log every hand edit the author makes in `raw-context/author-edits.md`, and every recurring wordy
  pattern in `style/tightenings.md`. If a new rule is general, suggest adding it to the playbook.
