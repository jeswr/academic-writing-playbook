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
an **evidence** folder, are the **master documents**. Every skeleton unit gets a **hard word
budget** before anyone writes. **One writer model generates the paper from the masters**, never
from an earlier draft, guided by living style files: a **venue style guide**, a **words-to-cut**
dictionary and a record of language violations. A **blind reviewer from another vendor**, cast as
a demanding academic reviewer for whom length is never a plus, flags unclear sentences, vague
terms, buried points and sentences that add nothing; the writer revises, and every revision stays
within budget, so a clarification is paid for with a cut. Comments on a draft never patch the
prose: they go into the register and the masters, and the paper is regenerated from scratch; only
passages the author confirmed as final are copied verbatim. After **every** rewrite, a **language
review** catches the grammar and logic slips that fluent model prose hides. Only when content has
settled does the work switch to
**precision editing**: a ledger-based sharpening pass, line edits labelled by rule, and **cold
critique from a model from a different vendor**, repeated until the critic finds nothing worth
cutting. References and length come last. Every working draft is published where reviewers can
read and comment on it.

## What is in here

| Path | What it is |
|---|---|
| [`WORKFLOW.md`](WORKFLOW.md) | The end-to-end process, stage by stage, with who does what and which file each stage reads and writes. Start here. |
| [`rules/prose-rules.md`](rules/prose-rules.md) | The writing rules: terms, concision, precision, argument flow, front matter, register, making the case (why the problem survives the obvious fix, novelty, guarantees and limits, negative results). Each has a reason and a check you can run. |
| [`rules/editing-module.md`](rules/editing-module.md) | The precision-editing module: claim ledger, structural cut, rule-labelled line edits, cold critique, triage. Applies only to editing prose, not drafting. |
| [`rules/sharpening-pass.md`](rules/sharpening-pass.md) | A mechanical pass that makes one section as short as possible with the same meaning, verified by a before-and-after ledger. |
| [`rules/review-rounds.md`](rules/review-rounds.md) | How review rounds run: language review, cross-model critique, author comments, co-author feedback, and how each is folded back in. |
| [`rules/keeping-in-sync.md`](rules/keeping-in-sync.md) | How a paper, the specifications it describes, their code and the measurements stay in step: a dependency graph, a ledger, a checker, comments that flow down to the specification and code and back up, and a daily sweep. |
| [`rules/outside-tools.md`](rules/outside-tools.md) | Which published writing skills and review tools the method uses, at which stage, and the rules for them: report-only, findings without scores, cross-vendor, consent, several critics merged. Lists the tools not used and why. |
| [`templates/`](templates/) | Blank, annotated starting points for the per-paper files: goals, structure, paragraph skeleton, comment register, terminology (glossary), forbidden wording, stable text, words-to-cut, language violations, venue style guide, reviewer persona, author-edits log, formatting preferences for shared documents, raw-context folder, drafting brief, draft notes. |
| [`templates/language-violations.md`](templates/language-violations.md) | A starter record of 65 types of English-language slip in five families (grammar, meaning and logic, terms, sentence shape, paragraphs), each with a spot test and an example. The checklist for the language review after every rewrite. |
| [`prompts/`](prompts/) | Copy-paste prompts for each model step: structure draft, facts sheet and budgeted outline, full rewrite, blind review, revision within budget, venue calibration, language review, cold critic, critique triage, comment intake. |
| [`tools/`](tools/) | `check_budget.py` (words per section against the budget and the previous draft), `check_lengths.py` (sentence, paragraph and section measures against targets), `searches.sh` (grep for banned and vague patterns), `check_conservation.py` (the numbers, citations, hedges and terms an edit lost or added), `check_refs.py` (deterministic reference and link checks for every build) and `llm_call.py` (one bare API call to a writer or reviewer model, with a cost log). |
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
       reviewer-persona.md # from templates/reviewer-persona.md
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

The method assigns roles, not products. What we use since 1.6.0 (16 December 2026), and why:

| Role | What it does | What we use |
|---|---|---|
| Writer | Writes and revises all text from the masters: facts sheets, outlines, skeletons, drafts, style files | GPT-6.3 Astra at its highest reasoning effort |
| Design model | Gives ideas on every design-level question (claim, structure, scope, what a method should do) before anyone decides; every change passes it | GPT-6.3 Astra |
| Reviewer | Blind review in the Stage 6 loop; the independent language read (Stage 6a, part B); cold critique of the structure (Stage 4) and of settled text (Stage 8) | Claude Fable 5.2, a different vendor from the writer |
| Orchestrator | Keeps the masters current, writes briefs, runs the scripts, publishes drafts; writes no text the author reads | Claude Opus, which also runs the language pass (Stage 6a, part A) |

Astra writes because, in our reviews, it was the more precise and terse technical writer of the
two, and because the author wanted every change to pass it. Fable reviews so that a second vendor
reads every sentence. Up to 1.5.0 the roles ran the other way (Claude Fable writing, GPT Astra
critiquing), with optional second writers; the principle is the same.

Run reviewers as bare API calls where you can ([`tools/llm_call.py`](tools/llm_call.py)), not
inside a coding agent whose harness is written for code. For budgeting: a full language review of
a 6,000-word draft with its record attached used about 25,000 input and 20,000 output tokens.

The one firm principle is that **the reviewer comes from a different vendor than the writer**, and
is not told who wrote the text. Two models from one family share blind spots and favour each
other's text; a reviewer from another family catches overclaims and drift that the writer cannot
see in its own text.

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
