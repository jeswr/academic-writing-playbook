# Words to cut: wordy pattern, tight replacement

A living dictionary for "<working title>". Version <n>, <date>. Companion to `style-guide.md` (the
sharpening pass, step S4) and `terminology.md`.

This file starts with generic entries that recurred in language-model drafts. Replace each generic
example with a real sentence from your draft as you meet it, and add entries as patterns turn up.
Examples marked "(vision paper)" come from the paper on which this playbook was developed.

## How to use it

1. Use it in step S4 of the [sharpening pass](../rules/sharpening-pass.md), after the sentence
   tests (S2) and the term replacements (S3). Work through one group at a time, A to N. Searches
   for each group are at the end and in [`tools/searches.sh`](../tools/searches.sh).
2. For each hit, make the replacement unless the entry's condition forbids it.
3. The ledger decides. If a replacement removes or changes a claim, a condition, a number, a
   citation or a defined term, restore the original.
4. Record each entry applied, by ID, in the section's log.
5. When an unlisted wordy pattern turns up twice in a draft, or once in an edit by the author, add
   an entry ("Adding an entry" below).

## How to read an entry

- **Find**: the pattern. A slash separates alternatives; X, Y and N stand for any words or number.
- **Replace with**: the tight form, or "delete".
- **Example**: a real sentence, then the tightened sentence.
- **Condition**: when not to apply the entry, or what must survive.

Each "after" shows one tightening and adds no fact. Where the author has typed their own wording
for a passage, theirs wins.

## The author's own tightenings

These are the models. Each is generalised by an entry below. Add every hand edit the author makes
that shortens or sharpens text.

| Date | Before | Author | Entry |
|---|---|---|---|
| <date> | "In this section we identify" | "This section identifies" | A1 |
| <date> | "<sentence>. The problem cuts both ways. For the lender, ..." | deleted the middle sentence | C |

Record also the words the author **added** for clarity. No tightening may undo them. (Vision paper:
"We name ten" became "We name ten properties"; "unlikely" became "less likely"; "it" became
"this" plus its noun. The author also split two ideas that one sentence joined, accepting short
sentences.)

---

## A. Signposts: the paper describing itself

The subject is the paper, a section, a table or the authors as narrators. Replace with a statement
about the subject matter, or delete (prose rules R7, R18).

| ID | Find | Replace with | Example | Condition |
|---|---|---|---|---|
| A1 | In this section/article/paper, we identify/describe/present ... | This section identifies ... | "In this section we identify" → "This section identifies" | Better still, open on the claim with no signpost. Keep "we" for what the authors did. |
| A2 | The first/second step (of the argument) is that X. | First, X. / or state the claim and drop the scaffold | (vision paper) "The first step of the argument is that these properties are needed." → deleted; the section opens with the claim | Never narrate the argument's structure; let the order of the text carry it. |
| A3 | This section reports/describes/discusses X, and then Y. | delete | "This section reports the measurements behind that claim, and then the evidence that the limits held." → delete | The sentence before it must state the section's claim. If it does not, write the claim. |
| A4 | Each subsection below states/names ... | delete | "Each subsection below states why, and then names what supplies it." → delete | The subsections must follow one order without being told. |
| A5 | Each X below has a name, which Table N reuses. | delete | (vision paper) the sentence before a list of named failures | Keep each name identical in the text and the table; the reader needs no notice. |
| A6 | Table N lists X, with A, B and C (its columns) | the sentence without the column list | "Table 1 names and defines the properties, with example standards and who maintains each." → "Table 1 names and defines the properties." | A sentence that points to a table does not list its columns. |
| A7 | A case ... shows the problem. + the case | For example, + the case | "A case outside the running example shows the problem. When <X> happened, ..." → "For example, when <X> happened, ..." | Keep "For example," before a case from outside the running example. |
| A8 | ..., and this section covers X only. | delete the clause | | The heading says what the section covers. |

## B. Throat-clearing frames

The real subject and verb sit inside a frame. Unwrap the statement (R9).

| ID | Find | Replace with | Example | Condition |
|---|---|---|---|---|
| B1 | What is missing is X. | the real subject with "no", "not yet" or "lacks" | "What is missing is withdrawal. Expiry dates mark a credential as withdrawn, but no standard tells those who relied on it." → "Expiry dates mark a credential as withdrawn, but no standard notifies those who have already relied on it." | Parallel sections must still say what is missing, without a shared frame (R12). |
| B2 | One aim of this article is to X | We propose X / This article X | | "One aim" implies other aims the text never names. |
| B3 | One way to do X is Y. | Y can do X. | | "can" keeps the sense of "one way". |
| B4 | The aim is that X does Y. | X should do Y. | | "should" marks a proposal. Never state a proposal as a fact. |
| B5 | X is the answer to Y. / X answers Y. | X defends against / addresses / mitigates Y, with the mechanism | "The gate is the architecture's answer to prompt injection." → "The gate defends against prompt injection: no message it refuses reaches the model." | Never "prevents" or "solves" unless the evidence shows it. |
| B6 | We call X a *Y*. (X long) | A *Y* is X. | | The term leads. |
| B7 | By "X" we mean Y. | an apposition at first use | | No definition sentence in an abstract. |
| B8 | At the other end, / At the other extreme, | By contrast, | | Keep the spatial phrase only where a scale with two ends has been set up. |
| B9 | What X can supply is Y. | X can supply Y. / ..., but X can supply Y | | If the frame marked a contrast, "but" now states it. |
| B10 | It is worth noting that / It should be noted that / It is important to note | delete | | |

## C. Announcers and echoes

An announcer says something is coming; an echo says again what a neighbour says. Both hold no
ledger item. Delete, and move any one piece of content into the neighbour.

| ID | Find | Replace with | Example | Condition |
|---|---|---|---|---|
| C1 | One condition must be met. + the condition | the condition alone | "One condition must be met. The limits hold only if every route passes through the gate." → "The limits hold only if every route passes through the gate." | Keep "only if": it is the condition. |
| C2 | One limitation/problem remains. | delete; open the next sentence with "However," | | The connective keeps the turn. Never soften the limitation. |
| C3 | The X held throughout. / This worked. (before the result) | delete | "The limits held throughout. In 223 runs, no agent broke a limit." → "In 223 runs, no agent broke a limit." | A topic sentence that says more than the next one stays. |
| C4 | This evidence has limitations. / This approach has limitations. | delete | | Only the announcer goes. If the paragraph needs a topic sentence, name the kind of limitation. |
| C5 | Two things supply X. The first is A. ... The second is B. | name A and B in one sentence | | Not where the author keeps the enumerated form deliberately. |
| C6 | Several standards/methods address this. + the list | the list alone | | If the list needs a lead-in, give it content. |
| C7 | N parties/things do X. (before the sentences that name them) | delete | | The count adds nothing when the next sentences name them. |
| C8 | a second clause that restates the first | cut the restatement | "Each safeguard works inside one product and stops at the edge of that product." → "Each safeguard works only inside one product." | "only" carries what the cut clause said. |
| C9 | a fact stated again in a later place | keep one home; point to it | | The abstract, key points and conclusion may restate the central claim once. |

## D. Nominalisations

A noun does a verb's work and the actor is lost. Restore the verb and its subject.

| ID | Find | Replace with | Example | Condition |
|---|---|---|---|---|
| D1 | X accounts for the reduction in Y | the reduction as a verb, with its numbers | "Mandates account for the reduction in interruptions." → "Mandates cut interruptions from 5 to 1." | "accounts for" claims a cause: write it only with the numbers beside it. |
| D2 | What is missing is the practice of doing X. | Parties do not yet do X. | | "not yet" says absent now, not impossible. |
| D3 | make(s) X possible | enable(s) X | | "enable" is not "provide" or "guarantee". |
| D4 | X is a prerequisite for Y | Y depends on X | | Keep quantifiers such as "almost". |
| D5 | give(s) X no choice of Y | but not Y | "let users choose which accounts to share, but give them no choice of which records" → "let users choose which accounts to share, but not which records" | |
| D6 | the records of X exist only ... | X is recorded only ... | | Keep hedges such as "typically". |
| D7 | perform an analysis of / conduct an evaluation of / make a decision | analyse / evaluate / decide | | |

## E. Weak verb with a noun; phrasal verbs

| ID | Find | Replace with | Condition |
|---|---|---|---|
| E1 | take(s) actions for / carry out tasks for | act(s) for | |
| E2 | set out the idea of X | proposed / described X | Check the verb against the source. |
| E3 | run(s) a check on X | check(s) X | Keep "run N checks" where the checks are counted and named. |
| E4 | take X up | adopt X | |
| E5 | is distinct from | differs from | |
| E6 | A and B are both unable to | Neither A nor B can | |
| E7 | has to / have to | must | For necessity; "had to" in a narrative stays. |
| E8 | go without X | forgo X | |
| E9 | draw(s) a line between | the verb that says what is separated or checked | |

## F. "There is", "it is", clefts

| ID | Find | Replace with | Condition |
|---|---|---|---|
| F1 | There are X for Y. They include A, B and C. | X for Y include A, B and C. | Keep "include" if the list is not complete. |
| F2 | X is where Y learns Z. | At X, Y learns Z. | |
| F3 | We name N things: ... Together they are what X needs. | We name the N things that X needs: ... | |
| F4 | There is/are X that ... / It is X that ... | the real subject | Keep "there" as a place. |

## G. Redundant words and repetition

| ID | Find | Replace with | Condition |
|---|---|---|---|
| G1 | an evaluative adjective with no evidence in the sentence (mature, realistic, powerful) | delete, or give the evidence | |
| G2 | its own X and its own Y | its own X and Y | |
| G3 | own, as emphasis | delete | Keep where it contrasts with another party's. |
| G4 | itself, themselves, as emphasis | delete | Keep the reflexive as an object, or where it carries the point. |
| G5 | at all | delete | |
| G6 | a single X | one X | Where the number is the point. |
| G7 | just, for "only" | only | |
| G8 | X should do A. It should do B. | X should do A and B. | Only when both verbs serve one point; two independent claims stay in two sentences. |
| G9 | a noun repeated inside one sentence | a pronoun | Never where two nouns could be the antecedent; never for a term at its definition. |

## H. Padded phrases

| ID | Find | Replace with | Condition |
|---|---|---|---|
| H1 | in order to | to | Keep where two "to" would collide. |
| H2 | the fact that / due to the fact that | that / because | |
| H3 | in a form that software can read/evaluate | machine-readable | Keep the long form where the act is the point ("in a form an agent can query"). |
| H4 | X of this kind | X / such X | The noun must already be defined. |
| H5 | in its own way | differently | |
| H6 | in the near term | for now | |
| H7 | a number of; the majority of; a wide range of; is able to; prior to; in the event that; with regard to; in terms of; at this point in time; utilize | several or the number; most; many; can; before; if; about; the relation itself; now; use | |

## I. Negative frames

| ID | Find | Replace with | Condition |
|---|---|---|---|
| I1 | Nothing lets X do Y. | X cannot do Y. | Keep a negative that is itself the finding ("no agent broke a limit"). |
| I2 | nothing in X does Y | X does not do Y | |
| I3 | nothing in X lets Y do Z | Y cannot do Z from X | |
| I4 | X shows A and leaves open whether B | X shows A, not whether B | A distinction readers get wrong is allowed. |
| I5 | X states a limit, and nothing in it stops Y from breaking it | X can state a limit but cannot enforce it | Then join the reason (R21). |
| I6 | not X but Y / rather than X, as a frame for a claim nobody disputes | Y | Keep it where readers do hold X. |

## J. A description where the paper has a name

After its definition a concept appears only as its name (R1, R3). The full list of descriptions
is in the "Use instead of" column of `terminology.md`; list here the ones that cost the most words.

| ID | Find | Replace with | Condition |
|---|---|---|---|
| J1 | <long description of a defined concept> | <the term> | The one definition keeps the description. |

## K. Pointers without a noun

| ID | Find | Replace with | Condition |
|---|---|---|---|
| K1 | X back(s) this property / the approach by doing Y | X does Y, with the thing named | The sentence still says who acts, what they do, and to what. |
| K2 | this property / the approach / the method (as a bare pointer) | the name | "each property" is fine. |
| K3 | afterwards / this / one, with no noun to point to | the noun | A noun in place of a pronoun may add a word; allowed. |
| K4 | something / things | the noun | |
| K5 | them ... Each ... them, across sentences | repeat the noun once | A key point must stand alone. |
| K6 | none of this / all of this | none of these <nouns> | |
| K7 | what it was told / what they state (a free relative where a noun exists) | the noun | |
| K8 | the gap / the gaps | name what is missing | Never count gaps or failures. |

## L. Passives that hide the actor

| ID | Find | Replace with | Condition |
|---|---|---|---|
| L1 | is addressed by X | X, with a verb that says what it does | The verb must be true of the mechanism ("contains", not "prevents"). A vague verb often hides a weak claim. |
| L2 | X is planned. | We plan X. | |
| L3 | is (never) treated as X, with no actor | name the component | Ask before naming an actor the draft does not name. |

Keep the passive where the actor is the topic of the sentence before, or where it puts the new
information last.

## M. Time words and emphasis

| ID | Find | Replace with | Condition |
|---|---|---|---|
| M1 | Today, as an opener; today inside a sentence | delete: the present tense says it | Keep where the sentence sets the present against the proposal. At most one per subsection. |
| M2 | already | delete, where no later state is in view | Keep where something exists before the proposal or an event. |
| M3 | then, as a loose "in that case" | delete, or so / therefore | Keep "then" for order in time or in a list. |
| M4 | also | delete, where the sentence does not add to something just named | Keep for a second function or second member of a pair. |
| M5 | very, really, quite, simply, clearly, indeed, actually, essentially, basically, of course, in fact | delete | |

## N. Numbers and units

| ID | Find | Replace with | Condition |
|---|---|---|---|
| N1 | one value in two units ("about 12 minutes (730 s)") | one unit in each place: rounded in the text, exact in the table | The exact value stays in the paper. |
| N2 | "percent" beside "%" | one form everywhere | "percentage points" is a different unit. |
| N3 | a figure from a table restated in a sentence of its own | fold it into the comparison and point to the table | |

---

## Do not tighten

These look like padding and are not. Step S5 must leave them.

1. **only**, where it states a condition or the limit of a claim ("only if", "only once").
2. **still**, where it marks a contrast that holds despite the clause before.
3. **Quantifiers, modals and hedges**: every, each, all, no, most, many, some, often, usually,
   typically, almost, about, can, may, should.
4. **Contrast words** such as "whole" ("shares the whole account") or "exact" ("a digest of the
   exact action") where the contrast is the point.
5. **Scope phrases**: "in one controlled study", "in 223 runs", "with model X", "medians of 5 runs".
6. **Spreads and denominators**: "(interquartile range 105 to 115)", "0 of 120", "4 of those 5".
7. **For example,** before a case from outside the running example.
8. **Fixed wording**: the one claim, text the structure keeps word for word, quotations.
9. **Words the author added for clarity.**
10. **Two short sentences that state two ideas.** Do not rejoin them to save a word. Rejoin only a
    claim and its own reason, condition or consequence.

---

## Searches

See [`tools/searches.sh`](../tools/searches.sh) for the full set. Group C's echoes and group G's
sentence-level entries (G8, G9) have no search: find them in steps S1 and S6.

## Adding an entry

1. **When.** The pattern occurs twice in a draft, or once in an edit or comment by the author.
2. **Test first.** The replacement must be shorter or more exact. Apply it to the example and
   compare ledgers: no claim, condition, number, citation or defined term may change.
3. **Where.** The group whose description fits. A new kind of pattern gets the next letter after
   N; add a search for it.
4. **ID.** The next free number in the group. Never renumber and never reuse an ID: logs cite them.
   An entry that proves wrong keeps its row, marked "withdrawn" with the reason.
5. **Row.** Find; Replace with; Example (a real sentence with its section and draft date, then the
   tightened sentence); Condition in one line.
6. **Log.** Add a line below. If the entry is not specific to this paper, also propose it to the
   playbook.

## Additions log

| Date | IDs | Source |
|---|---|---|
| <date> | A1 to N3 | Seeded from the academic writing playbook |
