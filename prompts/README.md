# Prompts

Copy-paste prompts for each model step of the [workflow](../WORKFLOW.md). Fill in the angle
brackets.

| Prompt | Stage | Model role |
|---|---|---|
| [structure-draft.md](structure-draft.md) | 4. Agree the structure | Writer |
| [build-style-files.md](build-style-files.md) | 5. Build the style files | Writer |
| [full-rewrite.md](full-rewrite.md) | 6. Generate a full draft | Writer, launched by the orchestrator |
| [merge-drafts.md](merge-drafts.md) | 6c. Merge the two drafts | Two blind judges (one per vendor), then a writer for combined units and seams |
| [language-review.md](language-review.md) | 6a. Language review, after every rewrite | Orchestrator (part A), then language reviewer from another vendor (part B) |
| [comment-intake.md](comment-intake.md) | 7. Review round | Orchestrator |
| [cold-critic.md](cold-critic.md) | 8. Precision editing, pass 4 | Cold critic (another vendor, fresh chat) |
| [apply-critique.md](apply-critique.md) | 6a, 7 and 8, triage | Editor |
