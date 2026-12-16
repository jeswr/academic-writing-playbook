# Outside tools

Many published skills, plugins and services offer help with academic writing. This file says
which of them the method uses, at which stage, and under what rules. It was compiled on
14 December 2026; re-check the list when a paper starts.

## The rule for any outside tool

An outside tool **reads a draft and reports**. Its findings go into the comment register and the
masters, and the next draft is written from those, as for any other review
([Stage 7](../WORKFLOW.md#stage-7-review-round)). Five conditions follow:

1. **Report-only mode.** Run every tool in the mode that leaves the draft unchanged. A tool that
   writes a draft, rewrites one or saves a "revised" copy is used only for its report.
2. **Findings, never scores.** A simulated reviewer's accept or reject verdict and its numeric
   scores are discarded. Successive versions of one model have given the same papers accept rates
   43 to 79 points apart, and almost every model review lands on the middle two scores of the
   scale ([Guo, 2026](https://arxiv.org/abs/2611.20608)). Language-model reviewers also rate
   machine-written papers above human-written ones ([LLM-REVal](https://arxiv.org/abs/2510.12367)).
3. **The cross-vendor rule holds.** A critic runs on a model from a vendor that did not write the
   draft. Where a tool only runs on the writer's vendor, take its output format and give that
   format to the other vendor's critic.
4. **Consent before sending a draft.** A tool that sends the unpublished draft to an outside
   service needs the same agreement from every author as a review by API
   ([Stage 6a](../WORKFLOW.md#stage-6a-language-review), "Sending drafts out").
5. **Several critics, deduplicated.** Different models catch different errors: in one benchmark
   the union of six models found 83% of planted errors, the best single model 72%
   ([Nguyen et al., 2026](https://arxiv.org/abs/2606.19749)). A single sample of model concerns
   covered 45% of the issues human reviewers later raised, and 79% to 85% after deduplication and
   a second round ([Parsa and Rezaei, 2026](https://arxiv.org/abs/2609.05788)). Merge the
   findings of every critic into one set of register rows before triage.

## Tools in use

| Tool | What it does | Stage | Notes |
|---|---|---|---|
| Reference lookup: the `reference-lookup` tools and the `citation-check` skill of [research-desk](https://github.com/najikay/claude-research-skills) | `verify_bibtex` checks each `.bib` entry against Crossref, arXiv, OpenAlex and Semantic Scholar. The skill also states what each cited source must contain for its sentence, and marks the claim supported only when it has read the source. | 6 (verify each new reference), 9 (final list) | Sends titles, DOIs and arXiv identifiers only. |
| [agent-style](https://github.com/yzhao062/agent-style) | 21 rules for prose: 12 traced to Strunk and White, Orwell, Pinker or Gopen and Swan, and 9 observed in model output. `agent-style review --audit-only` prints the deterministic checks as JSON; `--compare a.md b.md` gives a per-rule difference between two drafts. | 5 (seed `forbidden.md` and the style guide), 6a (mechanical pass); its per-rule counts can go to the Stage 6 reviewer | Its rule to state things positively is [R9](prose-rules.md); its rule to match verbs to the evidence is H1 and R17. Its title-case rule for headings yields to the venue template. Its skill path writes a revised copy: use the CLI report. |
| [OpenAIReview](https://github.com/ChicagoHAI/OpenAIReview) | Reviews the paper passage by passage and quotes the passage behind every comment. Reads LaTeX, Markdown and PDF. | 8, step 4, beside the cold critic | Run it on the vendor that did not write the draft. Expect false positives and nitpicks; triage as usual. Sends the draft to an API. |
| `paper-critique` skill of [research-desk](https://github.com/najikay/claude-research-skills) | A table of claim, location, evidence, verdict (supported, partly, unsupported, or overstated with the weaker wording) and fix; ranked major issues; the five questions a reviewer is most likely to ask. | 8, step 1 (claim ledger), and the output format for the step 4 critic | |
| `academic-paper-reviewer` skill of [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | A panel of five roles: venue fit, three reviewers and a devil's advocate. It can be bound to stated review criteria. | 7, one simulated round before co-authors read | Bind it to the review criteria in `style/venue-requirements.md`. It pauses to confirm its reviewer cards. Keep the findings only. |

A **venue reviewer prompt** closes the gap these tools leave for a field they were not built for:
copy the venue's review criteria and reviewer guidance from `style/venue-requirements.md` into the
instructions of the Stage 8 critic or of OpenAIReview, and ask for findings against each
criterion.

## Tools not used, and why

| Kind | Examples | Reason |
|---|---|---|
| Pipelines that write the paper | academic-research-skills `academic-paper` and `academic-pipeline`; K-Dense Scientific Writer; `academic-paper-skills`; `paper-writer-skill`; `Research-Paper-Writing-Skills` | Each runs its own outline-to-draft loop and revises drafts in place, which replaces the masters. Their section guides target machine learning or medical venues. |
| Polishers that edit the source | `academic-writing-skills` (bahayonghang), `scientific-writing-skill` | They edit the draft. A report-only part, where one exists, duplicates the tools above. |
| Rewriters against AI detectors | `humanizer` and `humanizer_academic` | They rewrite. One can add details the draft does not contain; the other adds hedges and rebuilds sections. A paper that discloses its use of generative AI gains nothing from passing a detector. Their pattern catalogues seed [`forbidden.md`](../templates/forbidden.md). |
| Reviewer systems tuned to other fields | `paper-review-system` | Reviewer profiles for vision, machine learning, language and medical-imaging venues, with numeric scores. |
| General prose linters | Vale, proselint | agent-style and [`tools/searches.sh`](../tools/searches.sh) cover the same checks. |

## Ideas taken from the tools not used

The pipelines and rewriters are not used, but several of their checks fit the method and are now
part of it:

| Idea | Source | Where it went |
|---|---|---|
| Every number, citation and protected term in an edited passage must survive the edit, checked by a script | academic-research-skills token-conservation audit; humanizer_academic fidelity check | [`tools/check_conservation.py`](../tools/check_conservation.py), run in Stages 6 (each revision), 6a and 8 |
| An edit never moves a claim's strength, in either direction | academic-research-skills claim-strength ladder | [Sharpening pass](sharpening-pass.md), "Never changed by tightening" |
| Hedges that bound a claim are protected from length cuts and the abstract | academic-research-skills protected hedging phrases | Stage 9 |
| Calibrate on the author's own published papers as well as the venue's | academic-research-skills style calibration | Stage 5, venue style guide |
| A critic reviews the outline before any prose is written | `academic-paper-skills` (lishix520) outline review | Stage 4, cold critique of the structure (without its score) |
| The introduction makes three moves: territory, gap, contribution | Swales, as used by `scientific-writing-skill` and academic-research-skills | [`templates/structure.md`](../templates/structure.md) |
| One register row per request when a comment asks for several things | academic-research-skills commitment ledger | [`templates/comment-register.md`](../templates/comment-register.md) |
| Test whether adjacent sentences imply a relation the evidence lacks; test whether a paragraph could appear unchanged in another paper | academic-research-skills writing quality check | [`templates/language-violations.md`](../templates/language-violations.md), M24 and P5 |
| Compile in the venue template, run `chktex`, and check for undefined references | `academic-writing-skills` (bahayonghang) | Stage 9 |

The rebuild mode of humanizer_academic, which reduces a section to its claims and writes it again
from them, is the masters method applied to one section; it confirms the method and adds nothing.

[PaperMentor](https://arxiv.org/abs/2606.08857), a tutor that leaves comments inside Overleaf,
is worth a trial when a paper is written in Overleaf and its skill library covers the venue.
