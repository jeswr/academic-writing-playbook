# Prose rules

General rules for research prose. Each has a statement, a reason and a check you can run. Codes
in parentheses (T1, C4, H1, ...) point to the matching rule of the
[editing module](editing-module.md), which this file sharpens. A paper's own style guide
([template](../templates/venue-style-guide.md)) copies these, adds venue-specific targets and
gives before-and-after examples from its own draft.

Examples marked "(vision paper)" come from the paper on which this playbook was developed: a
vision paper about standards for language-model agents, with a running example of a family
("Sam") applying for a mortgage through an agent.

## Standing rules

These held throughout and override any rule below that seems to conflict.

- **Plain English.** Use common words. No needlessly complicated language. "Contact limits" is
  unclear; "spending limits" is not.
- **One idea per sentence.** If a sentence joins two different ideas with commas or "and", split
  it, even if both halves come out short. One idea means one claim together with its own reason,
  condition or consequence: never split a claim from its "because", "so", "if" or "only if"
  (R21).
- **One point per paragraph.** The first sentence states the point; every other sentence supports
  it; a new point starts a new paragraph. Sources: Strunk and White (the paragraph as the unit of
  composition, opened by a topic sentence); Williams and Bizup, *Style: Lessons in Clarity and
  Grace*; Gopen and Swan, "The Science of Scientific Writing" (1990).
- **No vagueness.** Name the specific thing.
- **No repetition.** A fact, example or citation appears once; later mentions point back to it.
- **No redundant clauses.** "Counting money promised as well as money paid" says one thing twice.
- **One message.** Every section serves the paper's one message. Cut any paragraph that argues
  something else.
- **Quotations go in quotation marks.** Spelling follows the venue (US or UK), including in
  wording the author typed in the other spelling.
- **"Model" is ambiguous in computing.** Define "language model" once, early (for example "a large
  language model or a similar non-deterministic system"), and never write bare "model" where it
  could be read as a data model or a theoretical model.
- **Do not infer gender.** A person in a running example who has no stated pronoun is referred
  to by name (or "they"), never "he" or "she" guessed from the name.
- **Never count the problems.** Name them. Counts of properties, steps, runs or calls are fine.
- **Register: precise, mature, measured.** Define terms before use, state claims at the strength
  the evidence supports, and leave out conversational asides, rhetorical questions and slogans.
  Not journal-dense either.

## Terms

**R1. One concept, one name.** Every concept the paper discusses more than once has one name in
the terminology document. Define it once, at first use, then use the name unchanged: no synonym,
no paraphrase, no second definition, no variation for elegance. (T1)

- Why: a reader takes a new word for a new thing. Well-edited articles hold one name per concept.
- Check: search for every wording in the terminology document's "Use instead of" column. Zero hits
  outside quotations.
- Example (vision paper): eight wordings for one component ("vetted and deterministic software",
  "deterministic checks", "something reliable", "that component", "the deterministic gates", ...)
  became one defined term, *reference monitor*, used everywhere after its definition.

**R2. Use the established term, cited once.** Where the literature already names a concept, use
that name, cite its source once at first use, and gloss it in one clause of plain words. Coin a
term only where no established one exists, and keep the coinages to a handful.

- Why: an established term carries its known properties to an expert and gives a general reader a
  word to look up.
- Example (vision paper): "every route to paying, signing or sending passes through the outbound
  gate" became "complete mediation [Saltzer and Schroeder 1975]"; "a signed, append-only record"
  became "a tamper-evident log [Crosby and Wallach 2009]"; "all-or-nothing access" became
  "excessive agency".
- Ask the question explicitly once per draft: where else could an existing term replace our own
  wording?

**R3. Once named, never described again.** After its definition a concept appears only as its
name: no appositive restating it, no later re-explanation.

- Check: for each defined term, search for the key words of its definition. They occur once.

**R4. One name, one sense.** A defined term has one sense in the whole paper. Do not use it in its
everyday sense too, and do not let one word carry two technical senses.

- Example: "limit" for a bound a person sets, and "limitation" for a shortcoming of the work;
  "sandbox" for containment, and "test environment" for where the measurements ran.

**R5. Name the parties.** Write who acts: the sender, the receiver, the lender. Avoid "the other
side", "both sides", "counterpart". Use a collective word only when it is accurate ("between
parties" if people and services are included, not "between organizations").

**R6. Define before use; gloss each standard or acronym once.** Nothing appears before its
definition or gloss. At first mention, a standard gets a gloss of at most eight words saying what
it is; afterwards, its bare name.

- Check: walk the draft against the glossary master (`style/terminology.md`). For every term,
  find its first occurrence; it must be the place the glossary records as "Defined in", and the
  definition must come before any use, including in the abstract, captions and tables. A term the
  draft uses that the glossary lacks is added to the glossary first, then defined.

**Keep orthogonal concepts apart.** If two or three concepts are routinely conflated in the field,
say once that they are separate and never let one stand for another. (Vision paper: identifiers,
attributes and authentication; ontologies versus the languages they are written in.)

## Concision

**R7. Every sentence adds a fact or a step.** Delete a sentence that only announces, echoes or
narrates the paper. Two tests. *Deletion*: remove it; if no claim, condition, number, citation or
step of reasoning is lost, leave it out. *Absorption*: if it only introduces a list or a turn,
move its one piece of content into the next sentence as an ordinal, a connective or a noun.
(C1, C2, C3)

- A topic sentence that states its paragraph's point is not an announcer.
- Check: read every sentence under 12 words, and every sentence containing "section", "below",
  "above", "following", "step", "remains", "exist", "shows".
- Example: "One limitation remains. No check can observe what the receiver does afterwards." →
  "However, no check can observe what the receiver does with the data."

**R8. State each fact once, then point to it.** A later passage that needs a fact points back in
at most six words and adds only what is new. The abstract, key points and conclusion may each
restate the central claim once.

**R9. Assert; do not frame by negation.** Write the positive statement with its real subject.
Avoid "not X but Y", "X was never Y", "Nothing in X lets ...". Keep a negative only when the
negative is the finding ("no agent broke a limit") or a distinction readers get wrong. (C4)

- Example: "Nothing lets the lender's agent check what Sam's agent may do." → "The lender's agent
  cannot check what Sam's agent may do."

**R10. One qualifier per claim.** Qualify once, in the clause it limits, at the strength of the
evidence. No stacked hedges. (H1)

**R11. One illustration per point.** Give the one example that carries the point. Add a second
only if it shows what the first cannot.

**R12. Parallel sections share an order, not a sentence.** When several subsections cover
parallel items, give them one order of content but no shared frame: no opening word or frame
appears in more than about a third of them. A repeated frame reads as a form being filled in.
Write the shared order down as a move template in the structure
([workflow, Stage 4](../WORKFLOW.md#stage-4-agree-the-structure)) and check each subsection
against it, move by move, before a draft goes out.

- Example (vision paper): "Today" opened eight of ten subsections and "What is missing is"
  appeared in six. Both went.

**R13. Meet measured targets; never pad.** Targets come from the venue sample (see the
[style guide template](../templates/venue-style-guide.md)). They diagnose; they do not prescribe.
A section under the floor for sentence length has claims split from their reasons or announcers; a
section over a ceiling has stacked clauses. Never add words to reach a target. Concision is words
per claim, not words per sentence.

Starting targets, from ten recent articles in a magazine-style computing venue (replace with your
venue's measurements):

| Measure | Target |
|---|---|
| Median sentence length per section | 17 to 22 words |
| Sentences under 10 words | at most 12% |
| Sentences over 30 words | at most 10%; none over 40 |
| Argument paragraphs | median 60 to 120 words, three to six sentences |
| Paragraphs of one or two sentences | at most 20% |
| Sentences opening with a connective | 10% to 20% |
| Abstract | 150 to 200 words |
| Captions | tables at most 45 words, figures at most 40 |

The finding that matters most: a draft rewritten many times by language models is usually **not
wordy inside its sentences**. Its spare words are whole sentences (announcers, echoes) and facts
stated two to four times. Phrase-level tightening alone cuts little; deleting sentences and
repeated facts cuts a lot.

## Precision

**R14. Replace flagged vague words.** Keep a list in the paper's style guide of words that are
vague in that draft, with the problem and the replacement. Common entries:

| Flagged | Problem | Write instead |
|---|---|---|
| back, backs, backed by (an institution) | Does not say what the institution does | the act: maintains, governs, signs, accredits, audits, enforces |
| this property, the approach (as pointers) | Does not say which | the name |
| check (as a catch-all) | Does not say what is compared with what | verify a signature, compare an action with a policy, look up a source |
| things, something | Unnamed | the noun |
| gap, gaps | Does not say what is missing | name what is missing |
| efficient, robust, seamless, scalable | Abstract benefit (P2) | the mechanism or the measure |
| significant, substantial, large, most | Vague quantity (P1) | the number |
| realistic, mature | Unsupported adjective | the evidence, or cut |
| framework, policy (bare) | Several senses | always qualified |

**R15. Every pointer has a noun.** "This", "that", "these", "it", "they", "such" need a noun in the
same clause or one clear antecedent in the previous clause. Default to "this" plus the noun.

**R16. Name the actor and the act.** A sentence about who is responsible has the institution as
subject, the act as verb, the artifact as object. Use the passive only when the actor is the topic
of the previous sentence or does not matter.

**R17. Report each result with number, unit, denominator and scope; hedge once.** State the setup
(task, environment, model, runs, baseline) once, before the first result. One unit per quantity in
one place. A spread stays with its median. A measured result is not hedged; an interpretation is
hedged once. (P1, P3, H1, G1)

- Never let a sentence credit a cause the table does not support. If the draft says "X accounts
  for most of the reduction" and the table does not isolate X, the sentence goes or becomes an
  `[AUTHOR: ...]` question.

## Argument flow

**R18. A section opens with the sentence that says what it establishes.** Read only the first
sentence of every section, in order: together they should give the paper's argument. Where a
signpost is unavoidable, the section is the subject and the verb is specific: "This section
identifies ...", never "In this section we ...". One sentence, no list of what follows. Never
narrate the structure of the argument ("The first step of the argument is ...").

- Opening paragraphs of a major section run two to four sentences: what can be achieved, what the
  section defines or presents, and what results.
- A subsection opens with a rule or definition, not a scene.

**R19. One point per paragraph, one paragraph per point.** The converse of the standing rule: the
support for a point stays in its paragraph. A one- or two-sentence paragraph is allowed once per
section, as a transition.

**R20. Say how each sentence follows from the last.** Where adjacent sentences stand in a relation
of cause, consequence, contrast, condition or example, state it with one connective (because, so,
therefore, but, however, instead, if, for example), or open the sentence with what the previous
one ended on. A colon or full stop does not state a relation. (S1)

- Why: model-rewritten drafts open few sentences with a connective (3% in our draft against about
  20% in the venue sample), which is the measured source of their choppy feel.

**R21. Keep a claim and its reason in one sentence.** Split two independent claims, even if both
come out short. Do not split a claim from its own "because", "so", "if" or "unless".

- Example: "A prompt states a limit, and nothing in it stops a language model from breaking that
  limit. A language model is non-deterministic and can be persuaded by its input." → "A prompt can
  state a limit but cannot enforce it, because a language model is non-deterministic and its input
  can persuade it."

**R22. Each paragraph earns its place.** A paragraph stays only if it advances the one message by a
step its section promises, and holds something found nowhere else in the paper. A cut that removes
a citation or a number is proposed to the author, never made silently.

**Examples rule.** No sudden jump from general statements to a specific case. An example either
comes from the running example and names it, or is introduced as an example ("For example, ...")
in its own sentence.

**Delete before rewording.** A paragraph that restates what the next paragraphs or a table already
say is deleted, not tightened.

## Front matter, captions, tables, headings

**R23. Abstract and key points.** Follow the venue's length. No sentence that only defines a term:
define by apposition. Many venues' abstracts carry no citations and few or no numbers. A useful arc
in six moves, one or two sentences each: (1) the context and its promise; (2) "However", the
documented problem; (3) what the paper sets out; (4) the analysis it performs; (5) the artifact or
evaluation; (6) the result or call to action. Key points: each bullet is one claim a reader can
repeat, with no pronoun whose noun is in another bullet.

**R24. Captions, tables, headings.** A caption says in one sentence what is shown, then only what
the reader needs to decode it (symbols, units). Method detail goes in the text, once. A column head
is a term from the terminology document. A heading has at most six words, is a noun phrase or a
claim true on its own, has no question and no colon, and headings at one level share a form.
Never narrate a table in the text; state what it shows. In a table that rates items, use symbols
(✓, ✗, ∼) explained in the caption, not letter codes.

**R25. A figure or table illustrates; it is not the thing.** Write "the architecture shown in
Figure 1" or "the failures in Table 1", never "Figure 1 checks each message" or "the stores of
Figure 1". The figure shows a design; the design does the work.

- Check: search for "Figure" and "Table" as the subject of a verb other than "shows", "lists" or
  "summarises".

**R26. Codes from an outside list are named every time.** When the paper uses identifiers from
an external taxonomy (a risk list, a weakness catalogue, a requirements list), give the name with
the code in running text every time ("cross-site scripting (CWE-79)"), never a bare code. A table
may use bare codes when its caption says once what they are.

**R27. Software and websites are linked, not cited, where the venue allows.** A prototype, demo
site or code repository the paper describes goes in a footnote or an inline link at its first
mention and where the paper relies on it, rather than taking a numbered slot in a capped
reference list. Check the venue's guidance first, and save what it says.

**R28. A running example tags what it demonstrates, inline.** When a walkthrough shows the
paper's properties or principles at work, tag each one in italics in parentheses right after the
clause that shows it ("the server signs the receipt (*integrity*)"). Tag each once per step, at
its clearest clause. Do not end a step with a list of the properties it showed.

## Writing for the venue's reader

**R29. Write from the ground up for the venue's reader.** Assume a reader from the venue who knows
the field's basics but not your sub-area. Explain the sub-area's basics they need, in a sentence
each, before relying on them, and describe a system as a whole (what it takes in, what it gives
out, who uses it) before any of its parts.

- Check: give each section to someone from the venue outside the topic; every sentence that
  needs a term or a part the reader has not yet met fails.

**R30. Set the scene before narrowing.** The introduction moves from the motivating problem, to
what existing work does and where it stops, to what this paper contributes. Background (what a
reader must know to follow the paper) stays apart from related work (what others have done about
the same problem); one section never does both jobs.

- Check: label each introduction paragraph motivation, existing work or contribution; the labels
  must come in that order. Label each background paragraph "needed to follow" or "compares with
  us"; the second kind moves to related work.

**R31. Describe an approach by what it covers.** Say what a method, system or prior work does,
handles or guarantees, with its scope, rather than what it lacks or which other approach it is
not ([R9](#concision) for single sentences; this rule for whole descriptions). A limitation is
stated as the boundary of what it covers.

- Example: "Unlike X, our method does not need a trusted server." → "Our method runs with no
  trusted server; X needs one."

**R32. Keep the body light.** The body carries the claim, the idea of the method and the evidence.
Proofs, full algorithms, parameter tables, extra cases and implementation detail go in the
appendix or supplement, with a pointer, when the venue allows one.

- Check: for each paragraph, ask whether a reader who skips it can still follow the argument and
  trust the result. If yes, it moves to the appendix.

**R33. A placeholder says what it waits for.** A gap in a draft names what fills it and where it
comes from: `[Waiting for: timings from the second run]`, never `TBD`, `XX` or an empty table cell.
A placeholder never carries a guessed number.

**R34. Credit the software the work uses.** Name, with a link or citation as the venue prefers,
the libraries, provers, datasets and tools the system or the experiments depend on, at the point
the paper relies on each ([R27](#front-matter-captions-tables-headings) for how).

## Making the case

These rules answer the questions a senior reviewer asks of any contribution: why the problem
survives the obvious fix, what is new, why these parts, what is promised and where the method
fails.

**R35. Lead with the gap that scale does not close.** When the problem might seem to shrink as
the obvious approach improves (larger models, more data, faster hardware), the introduction says
why it remains: which property the improved approach still lacks, and why improving it does not
supply that property.

- Check: ask "would a stronger version of the obvious approach make this paper unnecessary?" The
  introduction answers no, with a reason.

**R36. State novelty against the closest work.** Name the closest existing work and say what this
paper adds to it, in the abstract or the introduction. "We propose X" is not a novelty claim;
"Y does A; X adds B, which Y cannot give because C" is. A combination of known parts is new only
when the paper says what the combination gives that no part gave alone.

- Check: a reader who knows the closest work can say, after the introduction, what is new.

**R37. Give the reason behind a list.** Every list of properties, requirements, principles or
categories comes with the idea that produces it (a model, a threat, a lifecycle, a definition),
so the reader sees why these items and why no others. If the list is pragmatic, say so and say
what it was chosen to cover.

- Check: for each item ask "why this one?", and for the list "what is missing?". The text
  answers both.

**R38. Separate guarantees from their limits.** State what the method guarantees; then, apart,
the assumptions it rests on (threat model, trusted parties, environment) and what it does not
cover. Never put a guarantee and its hedge in one sentence where the reader cannot tell which
holds ([R31](#writing-for-the-venues-reader) states each limit as a boundary).

- Check: a reader can write, from the text, three lists: guarantees, assumptions, non-goals.

**R39. Put negative results where readers look.** Failures, cases the method does not handle and
results against the hypothesis go in the results, and in the abstract or conclusion when they
bear on the claim, with how often and under which conditions they occur; never only in a closing
limitations paragraph.

- Check: a reader of the abstract and the results alone knows the main way the approach fails.

**R40. Answer a comment by sharpening, not adding.** When a reader finds a point unclear,
unconvincing or missing, first rewrite the sentence that should carry it. Add a sentence only
when no existing one can, and pay for it with a cut
([Stage 6 budgets](../WORKFLOW.md#stage-6-write-review-revise)).

- Check: compare word counts before and after a revision round; every added word traces to a new
  fact.

## References

- No `[cite: ...]` placeholders in any draft an author will read. Every named source is a fully
  formatted reference; an unverified fact carries `[check: reason]`.
- Verify every new reference against a lookup service (DOI, OpenAlex, arXiv, the RFC index) before
  use, and say which were verified.
- Prefer peer-reviewed and standards sources for capped reference slots; web sources can go in an
  online supplement if the venue allows one.
