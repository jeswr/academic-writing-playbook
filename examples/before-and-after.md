# Before and after

Edits from the vision paper on which the playbook was developed, each labelled with the rule it
applies. They show the kinds of change that mattered most on a draft that had been through many
rounds of model rewriting.

## The author's calibration example

The author rewrote the opening of a major section by hand, cutting about 400 words in four
paragraphs to about 75, and said: "This is what I mean when I say 'I think we can be more
concise'." It became the benchmark for every later draft: claim first, then what the section
does, then what results. No argument restated, no asides.

> Each failure of Section 4 can be minimised or mitigated through standardisation and regulation
> for agentic communication. We define ten properties that messages between agents must satisfy to
> achieve this. We present existing standards that partially, or wholly, satisfy each property, and
> discuss where governance and regulatory backing is required. The result is a conceptual framework
> for agentic standards.

What it cut: a paragraph narrating the steps of the argument, a paragraph saying what the
subsections would contain, a sentence explaining that failure names are reused in a table, and a
restatement of the previous section. Every one of them was a sentence about the paper rather than
about the subject.

## One concept, one name (R1, R2)

Before, eight wordings across the draft: "vetted and deterministic software"; "deterministic
checks"; "vetted, deterministic software"; "something reliable"; "that component"; "Such
software"; "the deterministic gates"; "the receiver's software".

After, one definition at first use, then the name everywhere:

> A *reference monitor* is vetted and deterministic software, outside the language model, that
> checks every message an agent receives and every action it proposes [Anderson 1972].

> An agent's limits hold when the language model only proposes and a reference monitor decides.

The author had asked: "Is there a good term we can introduce or re-use here to refer to such
vetted and deterministic software?" The established term from security engineering did the job
and gave expert readers a set of known properties for free.

## Delete the announcer (R7)

> ~~One limit remains.~~ ~~No~~ However, no check on the family's side can observe what the
> receiver does ~~afterwards~~ with the data.

The announcer held no claim; the connective keeps the turn; "afterwards" had no noun to point to.

## Assert instead of framing by negation (R9)

> ~~Nothing lets the lender's agent check~~ The lender's agent cannot check what Sam's agent may do.

## Keep a claim with its reason (R21)

Before (two sentences, 32 words):

> A prompt or a policy states a limit, and nothing in it stops a language model from breaking that
> limit. A language model is non-deterministic and can be persuaded by its input.

After (one sentence, 25 words):

> A prompt or a policy can state a limit but cannot enforce it, because a language model is
> non-deterministic and its input can persuade it.

## Name the actor and the act (R16)

> ~~Standards bodies and sector groups back this property by maintaining the ontologies.~~
> Standards bodies and sector groups maintain the ontologies that give shared meaning.

The author's comment: "'This property' and 'back' are vague."

## Do not let a sentence credit a cause the table does not show (R17)

> ~~Shared meaning accounts for most of the reduction in language-model calls and cost.~~

The table showed calls falling from 107 to 29 before the shared-meaning step existed. The sentence
went, and the text stated only what the table shows.

## A caption says what is shown (R24)

Before, 91 words, including the simulated person's response times and a remark about persistent
agents. After, 44 words:

> One mortgage application in the test environment, by setup (medians of 5 runs). Time is the
> total, then language-model, person and network-and-server time; the components are medians and
> need not sum to the total. Each run includes 9 to 31 s of runtime start-up.

The response times and the remark moved to the text, once. Moved, not cut: both were numbers or
claims.

## Signpost form (tightenings A1)

> ~~In this section we identify~~ This section identifies ...

The author's own edit. Better still, open on the claim and leave the signpost out.
