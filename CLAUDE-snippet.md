# Snippet for a paper project's CLAUDE.md or AGENTS.md

Copy the block below into the project's agent instructions and adjust the paths.

```markdown
## Academic writing

This paper follows the academic writing playbook (`writing-playbook/`, a submodule of
https://github.com/jeswr/academic-writing-playbook). Read `writing-playbook/WORKFLOW.md` before
any work on the paper.

- Masters: `paper/goals.md` (verbatim in every brief), `paper/structure.md` (its decision log wins
  over its outline), `paper/skeleton.md` (paragraph plan), `paper/raw-context/comment-register.md`,
  `paper/style/terminology.md` (glossary), `paper/style/forbidden.md`, `paper/stable-text.md` and
  `paper/evidence/`. Content changes go into the masters, as suggestions for the author; the paper
  is then regenerated from the masters, never from an earlier draft and never patched. Only
  stable text is copied verbatim.
- Style files: `paper/style/style-guide.md`, `paper/style/terminology.md` (one concept, one term),
  `paper/style/tightenings.md` (words to cut). The author's own wording:
  `paper/raw-context/author-edits.md`; reuse it where it fits.
- Full drafts and big rewrites: the write, review, revise loop (`writing-playbook/WORKFLOW.md`
  Stage 6). Hard word budgets per skeleton unit first; one writer model at its highest effort,
  with a brief from `writing-playbook/templates/drafting-brief.md`; a blind review by a model
  from another vendor under `paper/style/reviewer-persona.md`; a revision that stays within
  budget and no longer than the draft (`writing-playbook/tools/check_budget.py`); at most two
  rounds. Output to `paper/drafts/<date>/`. The orchestrator writes no text the author reads.
- Design-level questions (claim, structure, scope) go to <the design model> before anyone
  decides; the decision log records its view.
- Editing, tightening, revising, cutting or critiquing prose: read
  `writing-playbook/rules/editing-module.md` completely and follow it exactly.
- After every full rewrite and before publishing: a language review. First a pass against
  `paper/style/language-violations.md`, then a review by a model from a different vendor in a
  fresh context, as a bare API call where possible (`writing-playbook/prompts/language-review.md`).
  Add every new kind of slip to the record. Critique also comes from another vendor's model.
- Comments the author makes while a rewrite runs go into the structure at once; the writer
  rereads the structure before it finishes.
- Order of work: content and structure, then wording, then references and length. Do not raise
  length or reference-cap decisions while content is moving.
- No `[cite: ...]` placeholders; unverified facts get `[check: reason]`.
- Publish every working draft to <where reviewers read it>. Before writing to a shared document,
  check it for comments and tell the author about any that are open; add a new tab or version,
  never replace one; follow its `paper/style/formatting-<document>.md`.
- Venue: <name, article type, limits>. Spelling: <US/UK>. Never mention: <names, clients, results>.
```
