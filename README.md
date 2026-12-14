# Academic writing playbook

A reusable method for writing research papers with language-model help, built and tested while
writing a computer science vision paper for a magazine-style venue. It covers how to get from raw
notes to a submitted draft without the prose drifting into vague, repetitive, overclaimed text,
which is what repeated rounds of model rewriting tend to produce.

The playbook is meant to be dropped into any paper project and improved over time. Rules that
prove useful on one paper and are not specific to it get promoted here (see
[Iterating on the playbook](#iterating-on-the-playbook)).

## The method in one paragraph

Write down the author's **goals** and agree the **structure** before any prose: a bullet-point
document holding the paper's one claim, its section outline and a log of every decision the
authors make, then a **paragraph skeleton** that ties every paragraph to a goal, its decisions and
its evidence. These, with a **comment register** (every comment and how it was treated), a
**glossary**, a **forbidden-wording** checklist with rewrites, a manifest of **stable text** and
an **evidence** folder, are the **master documents**. A strong writer model **generates the whole
paper from the masters**, never from an earlier draft, guided by living style files: a **venue
style guide**, a **words-to-cut** dictionary and a record of language violations. Comments on a
draft never patch the prose: they go into the register and the masters, and the paper is
regenerated from scratch; only passages the author confirmed as final are copied verbatim. For
high-stakes drafts, **two writers from different vendors** write from the same masters, each
critiqued by the other's vendor, and the author picks the base. After **every** rewrite, a **language review** (a pass against
a growing record of language violations, then an independent read by a model from another vendor)
catches the grammar and logic slips that fluent model prose hides. Only when content has settled does the work switch to
**precision editing**: a ledger-based sharpening pass, line edits labelled by rule, and **cold
critique from a model from a different vendor**, repeated until the critic finds nothing worth
cutting. References and length come last. Every working draft is published where reviewers can
read and comment on it.

## What is in here

| Path | What it is |
|---|---|
| [`WORKFLOW.md`](WORKFLOW.md) | The end-to-end process, stage by stage, with who does what and which file each stage reads and writes. Start here. |
| [`rules/prose-rules.md`](rules/prose-rules.md) | The writing rules: terms, concision, precision, argument flow, front matter, register. Each has a reason and a check you can run. |
| [`rules/editing-module.md`](rules/editing-module.md) | The precision-editing module: claim ledger, structural cut, rule-labelled line edits, cold critique, triage. Applies only to editing prose, not drafting. |
| [`rules/sharpening-pass.md`](rules/sharpening-pass.md) | A mechanical pass that makes one section as short as possible with the same meaning, verified by a before-and-after ledger. |
| [`rules/review-rounds.md`](rules/review-rounds.md) | How review rounds run: language review, cross-model critique, author comments, co-author feedback, and how each is folded back in. |
| [`rules/outside-tools.md`](rules/outside-tools.md) | Which published writing skills and review tools the method uses, at which stage, and the rules for them: report-only, findings without scores, cross-vendor, consent, several critics merged. Lists the tools not used and why. |
| [`templates/`](templates/) | Blank, annotated starting points for the per-paper files: goals, structure, paragraph skeleton, comment register, terminology (glossary), forbidden wording, stable text, words-to-cut, language violations, venue style guide, author-edits log, formatting preferences for shared documents, raw-context folder, drafting brief, draft notes. |
| [`templates/language-violations.md`](templates/language-violations.md) | A starter record of 65 types of English-language slip in five families (grammar, meaning and logic, terms, sentence shape, paragraphs), each with a spot test and an example. The checklist for the language review after every rewrite. |
| [`prompts/`](prompts/) | Copy-paste prompts for each model step: structure draft, full rewrite, venue calibration, language review, cold critic, critique triage, comment intake. |
| [`tools/`](tools/) | `check_lengths.py` (sentence, paragraph and section measures against targets), `searches.sh` (grep for banned and vague patterns), `check_conservation.py` (the numbers, citations, hedges and terms an edit lost or added) and `llm_call.py` (one bare API call to a writer or reviewer model, with a cost log). |
| [`skills/academic-writing/SKILL.md`](skills/academic-writing/SKILL.md) | A Claude skill that routes paper work through this playbook. |
| [`CLAUDE-snippet.md`](CLAUDE-snippet.md) | A short block to paste into a project's `CLAUDE.md` or `AGENTS.md`. |
| [`examples/`](examples/) | Worked examples: a sharpening pass, before-and-after edits, and a filled-in decision log entry. |

## Using it in a paper project

1. **Bring the playbook in.** Either add it as a git submodule (`git submodule add
   https://github.com/jeswr/academic-writing-playbook writing-playbook`) or copy the folders you
   need. A submodule keeps the project pinned to a version and lets you pull improvements.
2. **Create the per-paper files** by copying from `templates/` into the paper's folder:

   ```
   paper/
     goals.md              # from templates/goals.md
     structure.md          # from templates/structure.md
     skeleton.md           # from templates/skeleton.md
     stable-text.md        # from templates/stable-text.md
     evidence/             # the source of every number, result and quotation
     style/
       style-guide.md      # from templates/venue-style-guide.md
       terminology.md      # from templates/terminology.md
       tightenings.md      # from templates/tightenings.md (the words-to-cut list)
       forbidden.md        # from templates/forbidden.md
       language-violations.md   # from templates/language-violations.md
       language-reviews/<date>/ # each draft's language-review reports
       formatting-<document>.md  # from templates/formatting-preferences.md, one per shared document
     raw-context/
       README.md           # from templates/raw-context-README.md
       author-edits.md     # from templates/author-edits.md
       comment-register.md # from templates/comment-register.md
     drafts/YYYY-MM-DD/    # one folder per generated draft: paper.md, notes.md, BRIEF.md
   ```

3. **Point your agent at it.** Paste [`CLAUDE-snippet.md`](CLAUDE-snippet.md) into the project's
   `CLAUDE.md`, or install the skill by copying `skills/academic-writing/` into the project's
   `.claude/skills/` (or your personal skills folder).
4. **Follow [`WORKFLOW.md`](WORKFLOW.md)** from Stage 0.

## Model roles

The method assigns roles, not products. What we used, and why:

| Role | What it does | What we used |
|---|---|---|
| Writer | Generates structures, skeletons and full drafts from the masters; writes the style files | Claude Fable, at its highest effort setting; for two-writer rounds, also GPT-6.3 Astra at high reasoning effort |
| Orchestrator | Keeps the files current, folds in comments, runs the scripts, publishes drafts, handles small edits | Claude Opus |
| Cold critic | Reviews a draft against the goals and the author's facts and reports only; never rewrites | GPT-6.3 Astra at high reasoning effort, in a fresh context (earlier GPT-6.2 Astra); in two-writer rounds, each draft is critiqued by the other writer's vendor |
| Language reviewer | After every rewrite: first the orchestrator's pass against the language-violations record, then an independent read of grammar, wording and logic in a fresh context | Claude Opus for the pass; GPT-6.3 Astra at high reasoning effort, as a bare API call, for the independent read (earlier GPT-6.2 Astra and GPT-6.1 Sol) |

Run reviewers as bare API calls where you can ([`tools/llm_call.py`](tools/llm_call.py)), not
inside a coding agent whose harness is written for code. For budgeting: a full language review of
a 6,000-word draft with its record attached used about 25,000 input and 20,000 output tokens.

The one firm principle is that **the critic comes from a different vendor than the writer**. Two
models from one family share blind spots; a critic from another family catches overclaims and
drift that the writer cannot see in its own text.

## Iterating on the playbook

- Each paper keeps its own copies of the style guide, terminology and words-to-cut files. Those
  copies fill with paper-specific entries.
- When a rule or a words-to-cut entry turns out to be general, open a pull request here that adds
  it in generic form, with one example. Record it in [`CHANGELOG.md`](CHANGELOG.md).
- When a rule proves wrong, do not delete it silently: mark it withdrawn with the reason, so
  older logs that cite it still make sense.

## Licence

Text is licensed under [CC BY 4.0](LICENSE). The scripts in `tools/` are also available under the
MIT licence ([`tools/LICENSE`](tools/LICENSE)).
