# Snippet for a paper project's CLAUDE.md or AGENTS.md

Copy the block below into the project's agent instructions and adjust the paths.

```markdown
## Academic writing

This paper follows the academic writing playbook (`writing-playbook/`, a submodule of
https://github.com/jeswr/academic-writing-playbook). Read `writing-playbook/WORKFLOW.md` before
any work on the paper.

- Source of truth: `paper/structure.md`. Its decision log wins over its outline. Content changes go
  here, as suggestions for the author; the paper is then regenerated from scratch, never patched.
- Style files: `paper/style/style-guide.md`, `paper/style/terminology.md` (one concept, one term),
  `paper/style/tightenings.md` (words to cut). The author's own wording:
  `paper/raw-context/author-edits.md`; reuse it where it fits.
- Full drafts and big rewrites: the strongest writer model at its highest effort, with a brief from
  `writing-playbook/templates/drafting-brief.md`. Output to `paper/drafts/<date>/`.
- Editing, tightening, revising, cutting or critiquing prose: read
  `writing-playbook/rules/editing-module.md` completely and follow it exactly.
- Critique and language review come from a model from a different vendor than the writer, in a
  fresh chat (`writing-playbook/prompts/`).
- Order of work: content and structure, then wording, then references and length. Do not raise
  length or reference-cap decisions while content is moving.
- No `[cite: ...]` placeholders; unverified facts get `[check: reason]`.
- Publish every working draft to <where reviewers read it>.
- Venue: <name, article type, limits>. Spelling: <US/UK>. Never mention: <names, clients, results>.
```
