# Changelog

Record each change to the playbook: what changed, why, and which paper it came from. Never
renumber rules or words-to-cut IDs; mark withdrawn ones instead.

## 1.5.0 (14 December 2026)

- **Section freeze** (Master documents rule 2, `templates/stable-text.md`): a section the author
  says is good is frozen in `stable/<id>-v1.md` and copied byte for byte into every later draft
  and pass. It changes only for an error, a new result or decision, a term change or a forced cut,
  each as a new full version with a change note, shown to the author as a commented suggestion.
  Replaces the earlier rule that any later comment sent a passage back for rewriting. Added after
  the author asked that approved sections stop being regenerated each round.
- **Comment provenance**: the comment register records the draft each comment was made on and the
  model that wrote it, so a comment on one writer's style goes to that writer's brief only
  (WORKFLOW, "Audit the comments"; `templates/comment-register.md`).

## 1.4.0 (14 December 2026)

- **Outside tools** (new `rules/outside-tools.md`): a survey of published academic-writing skills,
  plugins and review tools, mapped to the stages. Five are used, each in report-only mode: a
  reference lookup (Stages 6 and 9), agent-style's mechanical audit (Stages 5, 6a and 6c),
  OpenAIReview as a passage-level critic (Stage 8), the `paper-critique` claim-verdict format
  (Stage 8 claim ledger) and a simulated reviewer panel bound to the venue's criteria (Stage 7).
  Rules: findings go into the masters, simulated scores and verdicts are discarded, the critic's
  vendor differs from the writer's, authors consent before a draft leaves, and findings from
  several critics are deduplicated before triage. Pipelines that write the paper, polishers that
  edit it and rewriters aimed at AI detectors are not used, because each would replace the
  masters. Added after the author asked which existing academic-writing skills to bring in.
- **Protected hedges** (Stage 9): before cutting to length, mark each hedge whose removal would
  strengthen a claim beyond its evidence, and keep it in the body and the abstract.
- **Ideas taken from the writing pipelines and rewriters** (listed in `rules/outside-tools.md`):
  `tools/check_conservation.py`, a script that reports every number, citation, code span, hedge
  and glossary term an edit lost or added, unit by unit, run after the Stage 6a fixes, the
  Stage 6c seam pass and the Stage 8 sharpening pass; no edit moves a claim's strength
  (sharpening pass); a cold critique of the structure before the author approves it (Stage 4);
  the author's own published papers as a second calibration sample (Stage 5); the three moves of
  an introduction (structure template); one register row per request (comment register); two new
  language-violation types, M24 (adjacent sentences that imply an unsupported relation) and P5 (a
  paragraph that could appear unchanged in another paper); a compile, `chktex` and undefined
  reference check in the venue template (Stage 9). Added after the author asked what the tools
  that write or rewrite papers do well.

## 1.3.0 (14 December 2026)

- **Merge stage** (new optional Stage 6c and `prompts/merge-drafts.md`): once content has settled,
  two drafts from different writers are merged unit by unit instead of one being picked. Two blind
  judges, one per vendor, choose per skeleton unit with reasons in a merge table; chosen
  paragraphs are copied byte for byte; only combined units and the seams are written; then the
  usual checks. Writers mark each paragraph with its skeleton unit ID. Added because each of two
  drafts was better in different places.
- **Machine-writing pattern catalogues** as a source of forbidden-wording diagnostics
  (`templates/forbidden.md`), with the academic exceptions; the language pass now runs the
  forbidden-wording checklist too. Rewriting tools built to pass AI detectors are not adopted.

## 1.2.0 (14 December 2026)

Generalised from later use of the method:

- **Rewrite from master documents, never from the last draft.** A new "Master documents" section
  in `WORKFLOW.md` lists the files a draft is written from; the writer gets no earlier draft, not
  even as a store of facts. Facts come from a new `evidence/` folder. The drafting brief, the
  full-rewrite prompt, the skill and the snippet now say the same. Added because drafts written
  with the previous draft in view kept its phrasing, its errors and its dropped comments.
- **Goals** (`templates/goals.md`, new Stage 2a): the author's statement verbatim, then numbered
  aims with the evidence for each. Every brief carries it; every skeleton paragraph names a goal.
- **Paragraph skeleton** (`templates/skeleton.md`, in Stage 4): numbered paragraph units under the
  structure, each with its job, goal, decisions, key points, evidence, first-use terms and space.
- **Comment register** (`templates/comment-register.md`): one row per comment with status and
  treatment, plus a coverage table checked after each draft.
- **Forbidden wording** (`templates/forbidden.md`): words, phrases, constructions and patterns,
  each with a diagnostic and a transformation.
- **Stable text** (`templates/stable-text.md`): passages the author confirmed as final, copied
  byte for byte with a digest; the one exception to rewriting from the masters.
- **Glossary master**: `templates/terminology.md` now takes definitions from cited literature and
  records first use; R6 gains a check against it.
- **Two writers** (optional Stage 6b): two vendors write from the same masters, each critiqued by
  the other's vendor; the author picks the base, judged against the goals.
- **New prose rules R29 to R34**: write from the ground up for the venue's reader; set the scene
  before narrowing, with background kept apart from related work; describe an approach by what it
  covers; keep the body light; a placeholder says what it waits for; credit the software used.
- **Workflow additions**: masters audit before and coverage check after each regeneration;
  exports carry figures as images; anonymised mirrors with a name search for double-anonymous
  venues.
- Model roles updated to the current critic (GPT-6.3 Astra).

## 1.1.0 (6 December 2026)

Techniques added since 1.0.0 during work on the same vision paper, generalised:

- **Language review after every rewrite** (new Stage 6a in `WORKFLOW.md`): the orchestrator's pass
  against the paper's language-violations record, then an independent review by a model from
  another vendor in a fresh context, then triage, then publishing. Each draft's reports are kept
  in `style/language-reviews/<date>/`. Added because fluent rewrites still carried grammar and
  logic slips (a verb used with the wrong object; a list that dropped one of its promised parts).
- **`templates/language-violations.md`**: a starter record of 63 types of English-language slip
  in five families (G grammar, M meaning and logic, T terms and words, S sentence shape,
  P paragraphs), each with What, Spot and an invented example, several drawn from named writing
  frameworks. Rules for using it: error or clarity, one rewrite per sentence, a fix never changes
  a claim, grow it and never renumber.
- **`prompts/language-review.md` rewritten**: part A (the orchestrator's pass) and part B (the
  other-vendor review against the record, asking for new slips, disagreements with the record,
  taxonomy gaps from named frameworks, and the top five changes). The earlier prompt stays for a
  first draft with no record yet, with a grammar item added.
- **Bare API calls for reviews and rewrites**: `tools/llm_call.py` sends a brief and files in one
  call with no coding-agent harness, refuses to fall back to another model, and logs tokens and
  estimated cost for every call.
- **Rewrites while the author comments**: comments that arrive during a rewrite go into the
  structure at once, and the brief tells the writer to reread the structure before it finishes.
  The brief's reading list adds the language-violations record and the last review lists; the
  writer's final rereads add a sentence-by-sentence check against the record and a move-by-move
  check of parallel subsections.
- **Move template for parallel subsections** (Stage 4, `templates/structure.md`, R12): a fixed
  sequence of moves every parallel subsection makes, checked move by move before release.
- **Decision-log sub-bullets**: a REVISED, RECONCILED or "wording fix" sub-bullet overrides its
  parent entry.
- **Publishing to shared documents**: check for comments before every write and tell the author
  about open ones; add a new tab per draft, never replace one; keep a reading-order tab; keep a
  living formatting-preferences file per document (`templates/formatting-preferences.md`); keep
  private material out of link-shared documents.
- **Cut lists**: in Stage 9 the writer proposes ranked cut lists with words saved per cut
  (`templates/draft-notes.md`, section e2), the author picks, and no decided point is dropped to
  reach a target. Page counts are estimated in the venue's template.
- **Submission documents** (Stage 10): cover letters and statements follow the paper's own method;
  the AI-use disclosure is drafted from the project's records with model versions; a short
  next-steps plan sets the last review window.
- **New prose rules** R25 (a figure or table illustrates; it is not the thing), R26 (codes from an
  outside list are named every time), R27 (software and websites are linked, not cited, where the
  venue allows), R28 (a running example tags what it demonstrates, inline). New standing rule: no
  gender for a person in a running example who has not been given one.
- Stronger wording, same practice: the writer runs at its highest effort on every rewrite.

Already in 1.0.0 and unchanged: the author-edits log reused by each rewrite, and changes asked
for in document comments made as suggestions, never direct edits.

## 1.0.0 (30 November 2026)

First version, collected from the work on a computer science vision paper (October to November
2026):

- The staged workflow: raw context, author questions, problem-to-solution map, structure,
  style files, regenerate-from-structure loop, precision editing, references and length.
- The precision-editing module (claim ledger, structural cut, rule-labelled line edits, cold
  critique by a model from another vendor, triage), brought in from earlier paper work.
- Prose rules R1 to R24, generalised from a venue style guide calibrated on measurements of ten
  recent articles.
- The sharpening pass, with its ledger and stop conditions.
- Templates for the structure, terminology, words-to-cut dictionary, venue style guide,
  author-edits log, raw-context folder, drafting brief and draft notes.
- Prompts, the length-check script and the searches script.
- A Claude skill and a CLAUDE.md snippet.
