# Workflow

The process runs in three phases, and the order matters:

1. **Content and structure.** What the paper claims, in what order, on what evidence.
2. **Wording.** Precise sentences, one term per concept, nothing said twice.
3. **References and length.** Choosing which sources fill the reference cap and cutting to the
   page limit.

Do not mix them. While content is still moving, do not spend effort on length, reference caps or
polish, and do not raise those decisions with the author. Polishing prose that will be regenerated
is wasted, and length pressure applied too early cuts content before anyone has agreed what the
content is.

The stages below are numbered for reference. Stages 6 and 7 form a loop that runs until the
content settles.

| Stage | Who | Reads | Writes |
|---|---|---|---|
| 0. Set up | Orchestrator | Venue's author guidelines | Folder layout, `style/venue-requirements.md` |
| 1. Gather raw context | Orchestrator | Every thread, document, comment and note about the paper | `raw-context/` |
| 2. Ask the author | Orchestrator | Raw context | Numbered questions; answers saved verbatim |
| 3. Map problems to solutions | Writer, then author | Raw context, answers | `raw-context/problem-solution-map.md` |
| 4. Agree the structure | Writer, then author | All of the above | `structure.md` |
| 5. Build the style files | Writer | Structure, sample of venue articles, author's edits | `style/style-guide.md`, `style/terminology.md`, `style/tightenings.md`, `style/language-violations.md` |
| 6. Generate a full draft | Writer | Drafting brief, structure, style files, previous draft as a fact store | `drafts/<date>/paper.md`, `notes.md` |
| 6a. Language review | Orchestrator, then language reviewer from another vendor | The new draft, the language-violations record | `style/language-reviews/<date>/`, the reviewed draft, new record entries |
| 7. Review round | Author, co-authors, critics; orchestrator folds in | The draft | Updates to structure, style files and author-edits log |
| 8. Precision editing | Writer as editor, critic from another vendor | Settled draft | Revised sections, change logs, `[AUTHOR: ...]` questions |
| 9. References and length | Orchestrator, author | Venue limits | Final reference list, supplement, length report |
| 10. Submit | Author | Submission checklist | Submission |

---

## Stage 0. Set up

- Create the folders shown in the [README](README.md#using-it-in-a-paper-project).
- Read the venue's author guidelines **from the live page**, and save the parts that bind the
  paper to `style/venue-requirements.md` with the date you read them: page limit, word guidance,
  reference cap and ordering, title rules, abstract and key-points rules, required statements,
  template, and anything on generality of evidence.
- If a page is blocked from the machine doing the work, read it through a browser that can reach
  it, or ask the author to save it as a PDF. Mark anything taken from a search-engine excerpt as
  "(excerpt)" and confirm it before submission.

## Stage 1. Gather raw context

Collect everything the paper could draw on into `raw-context/` (template:
[`templates/raw-context-README.md`](templates/raw-context-README.md)):

- the author's own messages about the paper, from every conversation, **verbatim**, with date
  and source;
- every comment and reply on every earlier version, each marked **addressed** or **not
  addressed**;
- text the author typed into documents themselves;
- lessons from building or measuring the system the paper describes;
- literature found so far, with where each source came from;
- an index of where everything else lives.

Rules: quote the author word for word and keep their spelling. Append, never overwrite. Keep
summaries in separate files that say they are summaries. Raw context is private working material.

**Audit the comments before anything else.** Earlier rewrites lose comments: a point the author
made once can vanish while an idea they questioned survives. Listing each comment as addressed or
not stops that.

If the paper will feed a longer work later (a thesis, a book), keep the raw context for both in
one place, and send tangents that do not serve the paper's one message to a notes file for the
longer work instead of the paper.

## Stage 2. Ask the author

Before drafting a structure, send the author a numbered list of questions: what the claim is, what
evidence counts, which framings are settled, what is out of scope, who the readers are. Batch them
so the author can answer in one go. Save the answers verbatim in `raw-context/`.

## Stage 3. Map problems to solutions

If the paper argues from problems to solutions, list every candidate problem with its solution
space in two columns, one or two words each, and a recommendation of Yes, Maybe or No for
inclusion. The author rules on each row. This settles scope before any prose exists, and it makes
the count of problems follow the evidence instead of a number that sounded good in an early draft.
**Never write a count of problems into the paper** ("seven challenges"): name them instead.

## Stage 4. Agree the structure

The writer drafts `structure.md` from [`templates/structure.md`](templates/structure.md). It is a
**bullet-point outline with key content points, not prose**. It holds:

- **the one claim**, worded exactly as the paper will state it;
- **standing rules** that every regeneration must follow (for example "one idea per sentence",
  "no `[cite: ...]` placeholders");
- **a decision log**: every ruling by the author or a co-author, numbered (D1, D2, ...), each
  marked DECIDED, PROPOSED or OPEN, with the verbatim source. Later decisions win over earlier
  ones and over the outline below them;
- **the outline**: for each section, its purpose in one line, then its content points, each
  tagged with the evidence it rests on;
- **a move template for parallel subsections**: when several subsections cover parallel items
  (one per property, problem or system), fix the sequence of moves every one of them makes, one
  short paragraph per move, for example: definition, failure without it, existing work, gap,
  who must act. A subsection may merge two one-sentence moves but never reorders them, and
  material that belongs to another item moves there. The headings carry no run-in labels for the
  moves, and no stock opener or closer repeats across subsections ([R12](rules/prose-rules.md)).
  Before each draft is released, read every such subsection move by move.

The author reviews the structure and approves it before any full draft is written. Agreeing the
argument at this level is far cheaper than finding out in prose that a section argues the wrong
thing.

## Stage 5. Build the style files

Before the first full draft, the writer builds four files, and the orchestrator keeps them
current after every round:

1. **Venue style guide** ([template](templates/venue-style-guide.md)). Calibrate it on evidence:
   take 10 to 15 recent articles from the venue, confirmed as published there, and measure them
   with [`tools/check_lengths.py`](tools/check_lengths.py): sentence length distribution,
   paragraph length, connective openings, hedges, abstract length, headings, captions, figures and
   tables, acronyms. Record what they do for openings, thesis placement, signposting and term
   definition. Then write rules, each with a statement, a reason, a check and a before-and-after
   from the current draft. Where the author's standing rules and the venue sample disagree, a
   table states which wins and how. The guide builds on the general rules in
   [`rules/prose-rules.md`](rules/prose-rules.md).
2. **Terminology** ([template](templates/terminology.md)): one row per concept with its one
   term, its one definition, where it is defined, its citation, and the wordings **not** to use.
   It also lists words with two senses, one verb per relation, and term conflicts left for the
   author, each with a recommendation the writer follows until the author rules.
3. **Words to cut** ([template](templates/tightenings.md)): a dictionary of wordy patterns and
   their tight replacements, each with a real example from the draft and a condition that says
   when not to apply it. It starts from the author's own edits.

4. **Language violations** ([template](templates/language-violations.md)): a growing record of
   the *types* of English-language slip found in the drafts (grammar, meaning and logic, terms,
   sentence shape, paragraphs), each with a definition, a spot test and an example with its fix.
   It is the checklist for the language review in Stage 6a. Copy the template before the first
   draft and use its generic entries for the first review; after each review, add every new kind
   of slip and swap invented examples for real ones.

Keep a fifth file, the **author-edits log** ([template](templates/author-edits.md)): every
wording change the author makes by hand, in any tool, verbatim. The writer reuses the author's
wording wherever it fits. If the author rewrites a passage to show what they mean ("this is what I
mean by concise"), that passage becomes the **calibration example** in the style guide.

## Stage 6. Generate a full draft

The orchestrator writes a drafting brief ([template](templates/drafting-brief.md);
[prompt](prompts/full-rewrite.md)) and the writer generates the **whole paper from scratch**:

- Inputs, in a fixed reading order: the structure (source of truth), the style guide, the
  terminology, the language-violations record, the slip lists from the last language reviews,
  the words-to-cut list, the author-edits log, the venue requirements, and the previous draft
  **as a store of facts, numbers, quotations and references only**. Where the new draft keeps a
  sentence a review flagged, the writer fixes it; it never reintroduces a flagged pattern.
- Never edit the previous draft into the new one. Repeated in-place rewriting degrades
  concreteness and clarity; regenerating from an agreed structure keeps the text anchored.
- Every source named gets a fully formatted reference. **No `[cite: ...]` placeholders**: authors
  read them as unfinished work. Only a fact that could not be verified carries
  `[check: reason]`. Verify new references with a lookup tool before use.
- Outputs: `paper.md`; `notes.md` with the length-script output, every open point where the
  writer took the recommendation, every `[check]`, and which author wordings were reused
  ([template](templates/draft-notes.md)).
- The writer rereads the whole draft before finishing: against the style guide's checklist;
  against the language-violations record, sentence by sentence; against the move template, move
  by move, for each parallel subsection; and as a reader from the venue who is not an expert in
  the topic.
- **The author can keep commenting while the writer works.** The orchestrator records each new
  comment in the structure as it arrives, and the writer rereads the structure just before it
  finishes and applies anything new.

Practical points:

- **Run the writer at its highest effort, every time.** Full drafts are the expensive,
  high-leverage step; no rewrite runs at a lower setting to save time.
- **Do blocked reads first.** A background writer cannot use a browser. Read any page the
  environment blocks in the main session before launching it, and save the text where the writer
  can read it.
- **Check, review, then publish.** The orchestrator runs
  [`tools/check_lengths.py`](tools/check_lengths.py) and [`tools/searches.sh`](tools/searches.sh),
  runs the language review (Stage 6a), and only then publishes the draft: a new tab or version in
  the shared document where reviewers comment, every shared copy the co-authors read, and the
  public paper page if there is one. Every working draft gets published, and each place readers
  go points to the latest draft.

## Stage 6a. Language review

Every full rewrite gets a language review before the authors read it. Fluent rewrites can keep
errors of grammar and logic that the writer misses in its own text.

1. **Language pass by the orchestrator.** Work through the language-violations record family by
   family, running each spot test against the draft ([prompt](prompts/language-review.md),
   part A). Record every hit.
2. **Language review by a model from another vendor**, in a fresh context
   ([prompt](prompts/language-review.md), part B), with the draft and the record attached. Run it
   as a **bare API call** where you can ([`tools/llm_call.py`](tools/llm_call.py)): a coding-agent
   harness wraps the model in instructions written for code, which can blunt its ear for prose.
   Log the cost of every call. Ask the reviewer also for disagreements with the record (examples
   that are not real slips, or fixes that are wrong) and for missing types drawn from named
   writing frameworks.
3. **Triage and apply** ([prompt](prompts/apply-critique.md)). Language fixes are wording, so
   they are applied to the new draft before it is published; this is the one place a generated
   draft is edited in place. A fix keeps every claim, number, citation and decided term. Where a
   fix would change a claim, it goes to the structure instead.
4. **Grow the record.** Add each new type, correct entries the reviewers showed to be wrong, and
   save the full slip lists in `style/language-reviews/<date>/` for the next writer to read.
5. If cuts are applied at the same time (Stage 9), keep the reviewed, uncut text as well
   (`paper-reviewed.md`), so the author can see what each cut removed.
6. Two drafts on one day get separate folders (`<date>-2`).

**Sending drafts out.** A review by API sends the whole unpublished draft, and the record's
quotations from earlier drafts, to an outside service. Check that every author agrees, and check
the service's data-retention terms. Keep review reports and cost logs in the paper's private
folder, not in a public repository.

Then publish.

## Publishing to shared documents

Drafts often go to more than one place: a commenting tool the author works in, a co-author's
shared document, a public paper page. For every shared document:

- **Check for comments before each write.** If there are comments that are not yet addressed,
  tell the author before writing, so they are handled rather than buried or overwritten.
- **Add, never replace.** Each draft goes in as a new tab or version; older ones and their
  comments stay.
- **Keep a reading-order page** first ("Read this first"), with the newest draft next: what to
  read and in what order (for example cover letter, paper, demo), with links that are updated
  whenever a draft is added.
- **Keep a formatting-preferences file** ([template](templates/formatting-preferences.md)) for
  each shared document (`style/formatting-<document>.md`): every layout or styling preference the
  authors give, with their words and the date, read before each write. Copying between tools
  often loses paragraph spacing, rotated table headers and figures; record each fix that should
  apply to later drafts.
- **Mind who can read it.** A document shared by link is public in practice: keep private raw
  context, contact lists and internal notes out of it.

## Stage 7. Review round

Reviewers read the published draft. Each kind of input has one destination:

| Input | Goes to |
|---|---|
| The author's comment that changes content or framing | The structure: a new decision-log entry or an edited content point, proposed as a **suggestion** for the author to accept, never as a direct edit |
| The author's own rewording of a passage | The author-edits log, verbatim; the writer reuses it next time |
| A wordy pattern the author cut, or one that recurs twice | A new words-to-cut entry |
| A term the author renames or questions | The terminology document |
| Co-author or supervisor feedback | Logged verbatim in raw context, then added at the top of the decision log as entries that win over the outline |
| Cold critique or language review from another model | Triaged as in [`rules/review-rounds.md`](rules/review-rounds.md); accepted points go to the structure or style files |

Comments on the draft never become patches to the draft. Comments that arrive while a rewrite
is running go into the structure straight away (Stage 6). When the round is folded in, go back
to Stage 6 and regenerate. Repeat until content settles. Details, including how to reply to comments,
are in [`rules/review-rounds.md`](rules/review-rounds.md).

## Stage 8. Precision editing

Once the content is settled, switch from regeneration to editing. Follow
[`rules/editing-module.md`](rules/editing-module.md):

1. A **claim ledger** for the whole paper: each paragraph's claim, its evidence, and every other
   place it appears. The author confirms one home per claim.
2. A **structural cut**: each claim stays only in its home.
3. **Line edits by rule**, one section at a time, run as the
   [sharpening pass](rules/sharpening-pass.md). Every change carries a rule code; nothing is
   added.
4. **Cold critique** by a model from another vendor ([prompt](prompts/cold-critic.md)), which
   reports and never rewrites.
5. **Triage** of each finding: fix now, ask the author, or reject with a reason
   ([prompt](prompts/apply-critique.md)).
6. Repeat 3 to 5 until the critic's lists of overclaims and deletable sentences are empty or
   trivial. The author reads each section aloud last.

## Stage 9. References and length

Only now:

- Choose the references that fill the venue's cap, preferring peer-reviewed and standards
  sources. Move other web sources (product pages, blog posts, press) to an online supplement if
  the venue allows one. Order and number the list as the venue requires; make sure every listed
  reference is cited.
- Cut to the page or word limit. The writer proposes **ranked cut lists** in `notes.md`: each
  cut with what it removes and the words it saves, low-loss cuts first. The author picks which
  lists or rows to take (a multiple-choice question works well), and the next rewrite applies
  them. Never meet the target by dropping a point the author decided. Cut repetition,
  scaffolding and second examples first. A cut that removes a number or a citation is proposed to the author,
  never made silently.
- Estimate page counts in the venue's own template, not from word counts alone: tables and
  figures change the answer.
- Write any required statements (for example "why this matters to readers"), each as a separate
  file.
- Check generality: if the evidence is one use case, show in a sentence or two how it is an
  instance of a wider pattern. Venues often name a single use case as weak evidence.

## Stage 10. Submit

**Submission documents follow the paper's method.** A cover letter, statement of interest or
response letter gets its own short structure, is drafted by the writer from it, goes through the
language review, and is published beside the draft for the co-authors to read.

**AI-use disclosure.** Draft it from the project's own records, not from memory: which models,
with versions, did what (brainstorming, first drafts, rewrites, reviews), how the rounds worked,
and which passages the authors wrote or rewrote by hand. Where records do not cover a period, ask
the authors rather than guess.

**Next steps.** Near the end, write a short, bulleted plan for the authors: the last review window
and its deadline, what each co-author is asked to read, and the venue's submission steps.

Run the checklist at the end of the style guide, the searches, and the length script one last
time. Confirm every "(excerpt)" claim about the venue on its live page. Disclose the use of
generative AI in the way the venue's policy requires.
